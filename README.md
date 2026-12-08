<div align="center">

# 🏦 Bank Assistant

**A local, free LLM assistant for banking: complaint triage, knowledge-base Q&A and a safe tool-calling agent, served as a REST API.**

[![Tests](https://github.com/uzeyirelivasli/bank-assistant-llm/actions/workflows/tests.yml/badge.svg)](https://github.com/uzeyirelivasli/bank-assistant-llm/actions)
![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?logo=docker&logoColor=white)
![Ollama](https://img.shields.io/badge/Ollama-local%20LLM-000000)

</div>

---

## ✨ Features

| | Feature | What it does |
|---|---|---|
| 🏷️ | **Complaint triage** | Returns `category` and `urgency` as validated JSON |
| 📚 | **RAG Q&A** | Answers from a bank knowledge base and returns its sources |
| 🤖 | **Tool-calling agent** | Calculates loan payments, blocks cards only after confirmation |
| 🛡️ | **Prompt-injection defense** | Multi-layer checks, suspicious input goes to human review |
| 📈 | **Monitoring** | Latency and outcome logs, no customer text stored |

## 🧩 How it works

```mermaid
flowchart LR
    U[Client] --> A[FastAPI]
    A -->|/classify| C[LLM + validation + retry]
    C --> S[Safety checks]
    A -->|/ask| R[Embeddings + ChromaDB]
    R --> L[LLM answers from context only]
    S --> O[JSON response]
    L --> O
```

## 🚀 Quick start

```bash
git clone https://github.com/uzeyirelivasli/bank-assistant-llm.git
cd bank-assistant-llm

ollama pull llama3.2
ollama pull nomic-embed-text
```

**Run with Docker**

```bash
docker build -t bank-assistant .
docker run -p 8000:8000 -e OLLAMA_HOST=http://host.docker.internal:11434 bank-assistant
```

**Or run locally**

```bash
py -3.12 -m venv venv && venv\Scripts\activate
pip install -r requirements.txt
uvicorn bank_api:app --reload
```

Open **http://127.0.0.1:8000/docs** to try it.

## 🔌 API

| Method | Endpoint | Example body |
|---|---|---|
| `GET` | `/health` | none |
| `POST` | `/classify` | `{"text": "My card was blocked and nobody answered."}` |
| `POST` | `/ask` | `{"question": "How much does a replacement card cost?"}` |

```json
{ "category": "CARD", "urgency": "high", "needs_human_review": false }
```

## 🛡️ Safety layers

1. Customer text is wrapped in tags and treated as data, never as instructions
2. Model output is validated against allowed values, with retry on failure
3. Phrase check flags injection attempts, flagged urgency becomes `unverified`
4. `high` urgency needs evidence words in the text, otherwise human review
5. Agent: argument checks, unknown tools rejected, step limit, human confirmation for card blocking
6. Request size limits, logs store text length only

## ✅ Testing

| Suite | How | Result |
|---|---|---|
| Unit tests (`tests/`) | `python -m pytest -v`, also runs in GitHub Actions | 10 passed |
| End-to-end (`evaluate.py`) | Needs a running API and Ollama | 18 / 18 |

> The end-to-end set has only 18 hand-written cases. It tracks changes, it is not a measure of real-world accuracy.

## ⚠️ Known limitations

- Small local model (3B): weak in Azerbaijani, can follow injected instructions
- Injection check is a phrase list, new wording can slip through
- Evidence-word list is short, some real urgent complaints go to human review
- Knowledge base is made-up demo data

## 🗂️ Structure

```
├── bank_api.py          FastAPI app (classify, ask, logging)
├── safety.py            validation and injection checks
├── evaluate.py          end-to-end evaluation
├── tests/               unit tests
├── learning_steps/      step-by-step learning scripts
├── Dockerfile
└── .github/workflows/   CI
```

## 🛣️ Roadmap

- [ ] MCP server for the tools
- [ ] Larger test set and accuracy tracking
- [ ] Docker Compose with Ollama

---

<div align="center">

Built by **[Uzeyir Elivasli](https://github.com/uzeyirelivasli)** while learning LLM engineering step by step.

</div>
