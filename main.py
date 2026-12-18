import os
import re
from html.parser import HTMLParser
from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama",
)

DOCS_FOLDER = "docs"


class HTMLTextExtractor(HTMLParser):
    """Убирает HTML-теги, стили и скрипты, оставляя чистый текст."""

    def __init__(self):
        super().__init__()
        self.text_parts = []
        self._skip = False

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style"):
            self._skip = True

    def handle_endtag(self, tag):
        if tag in ("script", "style"):
            self._skip = False

    def handle_data(self, data):
        if not self._skip:
            cleaned = data.strip()
            if cleaned:
                self.text_parts.append(cleaned)

    def get_text(self) -> str:
        return re.sub(r"\s+", " ", " ".join(self.text_parts))


def load_documents(folder: str) -> str:
    """Читает .txt, .html, .css и .js файлы из указанной папки."""
    if not os.path.exists(folder):
        os.makedirs(folder)
        return ""

    allowed_ext = (".txt", ".html", ".htm", ".css", ".js")
    documents = []

    for filename in sorted(os.listdir(folder)):
        filepath = os.path.join(folder, filename)
        if not os.path.isfile(filepath):
            continue

        ext = os.path.splitext(filename)[1].lower()
        if ext not in allowed_ext:
            continue

        with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
            content = f.read().strip()

        if content:
            documents.append(f"--- Источник: {filename} ---\n{content}")

    return "\n\n".join(documents)


    if text:
            documents.append(f"--- Источник: {filename} ---\n{text}")
            return "\n\n".join(documents)


def build_system_prompt(knowledge_base: str) -> str:
    if not knowledge_base:
        return (
            "Ты полезный AI-ассистент. В папке docs пока нет файлов, "
            "поэтому отвечай как обычный помощник на русском языке."
        )

    return (
        "Ты AI-ассистент с доступом к базе знаний проекта. "
        "Отвечай на вопросы пользователя на русском языке, опираясь СТРОГО на приведённые ниже документы. "
        "Обязательно указывай имя файла-источника. Если ответа в документах нет, честно скажи об этом и не выдумывай.\n\n"
        f"БАЗА ЗНАНИЙ:\n{knowledge_base}"
    )


def main():
    knowledge_base = load_documents(DOCS_FOLDER)
    files_count = knowledge_base.count("--- Источник:")
    print(f"RAG-ассистент запущен! Загружено документов из '{DOCS_FOLDER}': {files_count}")
    print("Команды: 'обновить' — перечитать папку docs, 'сброс' — очистить память, 'выход' — завершить.\n")

    chat_history = [{"role": "system", "content": build_system_prompt(knowledge_base)}]

    while True:
        user_input = input("Вы: ").strip()
        if not user_input:
            continue

        cmd = user_input.lower()
        if cmd in ("выход", "exit", "quit"):
            print("До связи!")
            break
        if cmd == "сброс":
            del chat_history[1:]
            print("\nПамять диалога очищена!\n")
            continue
        if cmd == "обновить":
            knowledge_base = load_documents(DOCS_FOLDER)
            chat_history = [{"role": "system", "content": build_system_prompt(knowledge_base)}]
            print(f"\nБаза знаний обновлена! Загружено документов: {knowledge_base.count('--- Источник:')}\n")
            continue

        chat_history.append({"role": "user", "content": user_input})

        try:
            response = client.chat.completions.create(
                model="qwen2.5:3b",
                messages=chat_history,
            )
            answer = response.choices[0].message.content
            chat_history.append({"role": "assistant", "content": answer})
            print(f"\nИИ: {answer}\n")
        except Exception as error:
            chat_history.pop()
            print(f"\nОшибка при запросе: {error}\n")


if __name__ == "__main__":
    main()
