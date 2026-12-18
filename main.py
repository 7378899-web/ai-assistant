from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama",
)

# Храним историю диалога, чтобы ИИ помнил контекст разговора
chat_history = [
    {
        "role": "system",
        "content": "Ты полезный AI-ассистент разработчика. Отвечай кратко и по делу на русском языке.",
    }
]

def ask_ai(prompt: str) -> str:
    chat_history.append({"role": "user", "content": prompt})

    response = client.chat.completions.create(
        model="qwen2.5:3b",
        messages=chat_history,
    )

    answer = response.choices[0].message.content
    chat_history.append({"role": "assistant", "content": answer})
    return answer

def main():
    print("AI-ассистент с памятью диалога запущен! (Команды: 'сброс' — очистить память, 'выход' — завершить)\n")
    while True:
        user_input = input("Вы: ").strip()
        if not user_input:
            continue
        if user_input.lower() in ("выход", "exit", "quit"):
            print("До связи!")
            break
        if user_input.lower() == "сброс":
            del chat_history[1:]
            print("\nПамять диалога очищена!\n")
            continue

        try:
            answer = ask_ai(user_input)
            print(f"\nИИ: {answer}\n")
        except Exception as error:
            print(f"\nОшибка при запросе: {error}\n")

if __name__ == "__main__":
    main()
