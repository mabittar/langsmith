# LangChain Intro – Python Backend

A minimal Python project that demonstrates a **LangChain LCEL chain** exposed
through a **FastAPI** endpoint, using **OpenRouter** as the LLM provider.

---

## Table of Contents

- [Architecture](#architecture)
- [Project Structure](#project-structure)
- [Prerequisites](#prerequisites)
- [Setup](#setup)
- [Running the Server](#running-the-server)
- [API Reference](#api-reference)
- [Usage Examples](#usage-examples)
- [Configuration](#configuration)

---

## Architecture

```
Client (curl / Postman / frontend)
        │
        ▼
   ┌──────────┐
   │  FastAPI  │   POST /chat
   └────┬─────┘
        │
        ▼
  ┌────────────┐
  │  LangChain │   LCEL chain: Prompt → LLM → StrOutputParser
  │   (LCEL)   │
  └────┬───────┘
       │
       ▼
 ┌─────────────┐
 │  OpenRouter  │   OpenAI-compatible API
 │  (LLM Hub)  │   https://openrouter.ai/api/v1
 └─────────────┘
```

---

## Project Structure

```
mod2-2/
├── .env.example        # Template for environment variables
├── .gitignore          # Ignores .venv, __pycache__, .env
├── pyproject.toml      # Project metadata, dependencies & tool config
├── README.md           # This file
└── src/
    ├── __init__.py     # Package marker
    ├── config.py       # Loads .env and validates settings
    ├── chain.py        # LangChain chain factory (LCEL)
    └── main.py         # FastAPI application
```

---

## Prerequisites

| Tool   | Version |
| ------ | ------- |
| Python | ≥ 3.11  |
| pip    | ≥ 26.0  |

You also need an **OpenRouter API key**. Get one at
<https://openrouter.ai/keys>.

---

## Setup

### 1. Create and activate a virtual environment

```bash
python -m venv .venv
source .venv/bin/activate   # Linux / macOS
# .venv\Scripts\activate    # Windows
```

### 2. Install project dependencies

```bash
pip install -e .             # runtime deps (editable mode)
pip install --group dev      # dev tools (ruff)
```

### 3. Configure environment variables

```bash
cp .env.example .env
```

Edit `.env` and add your OpenRouter API key:

```dotenv
OPENROUTER_API_KEY=sk-or-v1-your-key-here
OPENROUTER_MODEL=google/gemini-2.5-flash
```

---

## Running the Server

```bash
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
```

The server will be available at **http://localhost:8000**.

- **Swagger UI (interactive docs):** <http://localhost:8000/docs>
- **ReDoc:** <http://localhost:8000/redoc>
- **Health check:** <http://localhost:8000/health>

---

## API Reference

### `GET /health`

Returns server status.

**Response:**

```json
{ "status": "ok" }
```

---

### `POST /chat`

Send a question to the LLM and receive an answer.

**Request body (`application/json`):**

| Field           | Type     | Required | Default                          | Description                          |
| --------------- | -------- | -------- | -------------------------------- | ------------------------------------ |
| `question`      | `string` | ✅       | –                                | The user's question                  |
| `system_prompt` | `string` | ❌       | `"You are a helpful assistant."` | System message for the LLM           |
| `model`         | `string` | ❌       | Value from `.env`                | Override the OpenRouter model        |
| `temperature`   | `float`  | ❌       | `0.7`                            | Sampling temperature (`0.0` – `2.0`) |

**Response:**

```json
{
  "answer": "LangChain is a framework for building LLM-powered applications...",
  "model": null
}
```

---

## Usage Examples

### cURL

```bash
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"question": "What is LangChain?"}'
```

### cURL with custom options

```bash
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{
    "question": "Explain LCEL in LangChain",
    "system_prompt": "You are an expert Python developer. Answer concisely.",
    "temperature": 0.3
  }'
```

### Python (requests)

```python
import requests

response = requests.post(
    "http://localhost:8000/chat",
    json={"question": "What is LangChain?"}
)
print(response.json()["answer"])
```

---

## Configuration

All configuration is done via environment variables (loaded from `.env`):

| Variable             | Required | Default                   | Description                 |
| -------------------- | -------- | ------------------------- | --------------------------- |
| `OPENROUTER_API_KEY` | ✅       | –                         | Your OpenRouter API key     |
| `OPENROUTER_MODEL`   | ❌       | `google/gemini-2.5-flash` | Default model for the chain |

Browse available models at <https://openrouter.ai/models>.
