# 🤖 Local AI Assistant (Python + Ollama)

Консольный AI-ассистент на Python, работающий локально через **Ollama** с использованием стандартного **OpenAI-compatible API**. Обеспечивает полную приватность данных и автономную работу без облачных ключей.

## 🛠 Стек технологий

- **Язык:** Python 3.14
- **LLM-рантайм:** Ollama (`qwen2.5:3b`)
- **API-клиент:** `openai` (OpenAI Python SDK)

## 🚀 Как запустить проект локально

1. **Установите Ollama** с [официального сайта](https://ollama.com) и загрузите модель:

   ```bash
   ollama pull qwen2.5:3b
   ```

2. **Клонируйте репозиторий и перейдите в папку проекта:**

   ```bash
   git clone https://github.com
   cd ai-assistant
   ```

3. **Создайте и активируйте виртуальное окружение (Windows):**

   ```powershell
   python -m venv .venv
   .venv\Scripts\activate
   ```

4. **Установите зависимости и запустите ассистента:**
   ```powershell
   python -m pip install -r requirements.txt
   python main.py
   ```
