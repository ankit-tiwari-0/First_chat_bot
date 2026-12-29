# Ritik_bot ✦

Ritik_bot is an AI Analyst chatbot built with Python, Groq's OpenAI-compatible API, and Streamlit. It supports both a **command-line interface (CLI)** and a **dark, glassmorphic web UI** with automatic conversation summarization to keep context manageable across longer chats.

---
<img width="798" height="988" alt="image" src="https://github.com/user-attachments/assets/864b3ce2-72d0-4fff-9c34-232bcbe9b40c" />


## Features

- **Dual Interface:** Use it in the terminal (`chat.py`) or through a custom-styled Streamlit web app (`app.py`).
- **Groq-Powered Responses:** Uses Groq's OpenAI-compatible endpoint (`https://api.groq.com/openai/v1`) with `openai/gpt-oss-120b` for responses and `openai/gpt-oss-20b` for summarization.
- **Rolling Memory Summarization:** Every 5 assistant turns, the first 5 non-system messages are condensed into a single summary system message to keep the prompt compact.
- **Token-Checked CLI Mode:** Uses `tiktoken` (`cl100k_base`) in terminal mode to cap individual inputs at 20 tokens (with a session budget check built into the loop).
- **Custom Streamlit UI:**
  - Crimson-and-obsidian glassmorphic theme with animations and a hidden sidebar.
  - 3D flip hero card and quick-action tiles.
  - Session reset via the **New chat** button (`?action=reset`).
  - Reduced-motion CSS support.

---

## Project Structure

```text
.
├── chat.py            # Core CHATbot class, summarization logic, and CLI entry point
├── app.py             # Streamlit web interface
├── .env               # Local environment variables (not committed)
└── requirements.txt   # Python dependencies
