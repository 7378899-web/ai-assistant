from openai import OpenAI

# Подключаемся к локальному серверу Ollama
client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama",
)

def ask_ai(prompt: str) -> str:
    response = client.chat.completions.create(
        model="qwen2.5:3b",
        messages=[
            {"role": "system", "content": "Ты полезный AI-ассистент разработчика. Отвечай кратко и по делу на русском языке."},
            {"role": "user", "content": prompt},
        ],
    )
    return response.choices[0].message.content

def main():
    print("Локальный AI-ассистент (Ollama) запущен! Напишите вопрос (или 'выход' для завершения).\n")
    while True:
        user_input = input("Вы: ").strip()
        if not user_input:
            continue
        if user_input.lower() in ("выход", "exit", "quit"):
            print("До связи!")
            break

        try:
            answer = ask_ai(user_input)
            print(f"\nИИ: {answer}\n")
        except Exception as error:
            print(f"\nОшибка при запросе: {error}\n")

if __name__ == "__main__":
    main()

