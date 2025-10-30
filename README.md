# Legal Assistant (Django)

A Django-based legal assistant with a chatbot that ingests documents, builds embeddings, and serves responses via a web interface and APIs.

## Project Structure
- app/ — Django project settings and URLs
- chatbot/ — App containing ingestion, embedding, LLM client, views, and API endpoints
- models/, uploads/ — Data directories (ignored by Git, if configured)
- manage.py — Django management entrypoint

## Prerequisites
- Python 3.9+ installed and on PATH
- Git (optional)

## Setup

1) Create and activate a virtual environment
- PowerShell:
  - python -m venv .venv
  - . .\.venv\Scripts\Activate.ps1
- Command Prompt (cmd.exe):
  - python -m venv .venv
  - .\.venv\Scripts\activate.bat

2) Upgrade pip and install dependencies
- If you have a requirements.txt:
  - pip install -r requirements.txt
- Otherwise, minimally:
  - pip install django
  - Install any additional libraries your chatbot requires (e.g., openai, sentence-transformers, faiss-cpu, etc.).

3) Environment variables
- Configure any required API keys or settings referenced by `chatbot/llm_client.py` or other modules. Common examples:
  - OPENAI_API_KEY=your_key
  - Other provider keys as needed
- Use a local `.env` loader or set environment variables in your shell before running.

## Database
- This project uses SQLite by default (db.sqlite3).
- Apply migrations if needed:
  - python manage.py migrate

## Running the Development Server
- python manage.py runserver
- Visit http://127.0.0.1:8000/

## Chatbot App
- Web UI template: `chatbot/templetes/chatbot/chat.html`
- Main endpoints/routes are defined in `chatbot/urls.py` and included from `app/urls.py`.

## Document Ingestion and Embeddings
- Ingestion logic: `chatbot/doc_ingest.py`
- Embedding/index logic: `chatbot/embedding_index.py`
- LLM / model client: `chatbot/llm_client.py`

Typical workflow (example, adjust to your code):
- Place source documents into `uploads/` or appropriate folder used by your ingest script.
- Run your ingestion script to parse documents and build/update the index. For example:
  - python -m chatbot.doc_ingest
  - or python chatbot/doc_ingest.py

Check `doc_ingest.py` and `embedding_index.py` for required arguments or configuration.

## Running Tests
- python manage.py test
- Or run specific app tests:
  - python manage.py test chatbot

## Git: Resetting to a Clean Repo (optional)
If you need to remove old history and reinitialize Git on Windows PowerShell:
- Remove old .git folder:
  - Remove-Item -Recurse -Force .git
- Reinitialize:
  - git init
  - git add .
  - git commit -m "Initial commit (clean repository)"

## Common Troubleshooting
- Command not found for `rmdir /s /q`: Use PowerShell-friendly `Remove-Item -Recurse -Force .git`.
- Virtual environment activation policy on PowerShell: If `Activate.ps1` is blocked, run PowerShell as Administrator and execute:
  - Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
- Missing dependencies: Install packages listed in code imports (e.g., `pip install openai`, etc.).
- Database locked or migration issues: Delete `db.sqlite3` (if safe) and run `python manage.py migrate` again.

## Creating requirements.txt
- pip freeze > requirements.txt

## License
Specify your license here (e.g., MIT).