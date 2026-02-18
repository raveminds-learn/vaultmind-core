# VaultMind

Multi-agent personal finance AI that runs entirely on your own machine.
Tax documents, payslips, and bank statements are processed locally by Mistral via Ollama.
No cloud. No API keys. No data leaves your device.

---

## What it does

VaultMind lets you upload your financial documents and ask plain-English questions about
your finances. A Coordinator Agent routes your query to the right specialist agent, which
uses your real data to generate a reasoned response — all powered by a local LLM.

Phase 1 ships with the Budget Agent. Investment, Tax, and Goals agents follow in later phases.

---

## Prerequisites

- Docker Desktop installed and running
- 8 GB RAM minimum (16 GB recommended)
- 8 GB free disk space (for models and data)
- Mac, Windows, or Linux

No Python installation required. Everything runs inside Docker.

---

## Quick Start

**Mac / Linux**

```bash
chmod +x start.sh
./start.sh
```

**Windows**

Double-click start.bat or run it from Command Prompt.

The script will:
1. Start all containers via Docker Compose
2. Pull Mistral and nomic-embed-text on first run (approx 4 GB, one-time only)
3. Open your browser at http://localhost:8501

Subsequent launches take about 10 seconds. Models are cached and never re-downloaded.

---

## Services

| Service    | URL                    | Description                        |
|------------|------------------------|------------------------------------|
| VaultMind  | http://localhost:8501  | Main Streamlit UI                  |
| n8n        | http://localhost:5678  | Workflow automation editor         |
| Ollama     | http://localhost:11434 | Local LLM API (internal use only)  |

---

## Project Structure

```
vaultmind/
|
|- app/
|   |- main.py                  Entry point for Streamlit
|   |- coordinator.py           Coordinator Agent - routes queries to agents
|   |
|   |- agents/
|   |   |- budget_agent.py      Budget Agent - spending, cashflow, savings
|   |
|   |- mcp/
|   |   |- server.py            MCP server - exposes tools to Mistral
|   |   |- tools_budget.py      MCP tool definitions for Budget Agent
|   |
|   |- memory/
|   |   |- lancedb_client.py    Vector database wrapper
|   |   |- embeddings.py        Embedding generation via Ollama
|   |   |- sqlite_client.py     Structured data queries
|   |
|   |- ingestion/
|   |   |- csv_parser.py        Bank statement CSV parsing
|   |   |- pdf_parser.py        Digital PDF parsing via pdfplumber
|   |
|   |- ui/
|       |- chat.py              Chat interface component
|       |- dashboard.py         Budget charts and visualisations
|       |- upload.py            File upload handler
|
|- data/
|   |- lancedb/                 Vector tables stored on host disk
|   |- sqlite/                  Structured database stored on host disk
|   |- uploads/                 User uploaded files stored on host disk
|
|- n8n_workflows/
|   |- csv_watch.json           Auto-ingestion workflow
|   |- weekly_report.json       Weekly budget summary workflow
|   |- spend_alert.json         Overspend alert workflow
|
|- scripts/
|   |- init_db.py               Initialise SQLite schema on first run
|   |- seed_data.py             Optional synthetic data for testing
|
|- .env.example                 Environment variable template
|- .gitignore                   Excludes data/, .env, model cache
|- docker-compose.yml           All services definition
|- Dockerfile                   VaultMind app container
|- requirements.txt             Python dependencies
|- start.sh                     Startup script for Mac and Linux
|- start.bat                    Startup script for Windows
|- README.md                    This file
```

---

## Data Persistence

All data is stored in the ./data folder on your host machine, mounted into containers as
volumes. No data is stored inside Docker containers.

| Data                  | Location                    | Persists on restart |
|-----------------------|-----------------------------|---------------------|
| Transactions          | ./data/sqlite/vaultmind.db  | Yes                 |
| Budget Agent vectors  | ./data/lancedb/budget/      | Yes                 |
| Uploaded files        | ./data/uploads/             | Yes                 |
| n8n workflows         | ./data/n8n/                 | Yes                 |
| Ollama models         | Docker named volume         | Yes                 |

Restarting your laptop or Docker does not affect your data.
The only way to reset VaultMind is to manually delete the ./data folder.

---

## Supported File Formats

Phase 1 supports digitally generated PDFs and CSV files only.
Scanned or photographed documents are not supported in this phase.

| Format         | Use case                                 | Supported |
|----------------|------------------------------------------|-----------|
| CSV            | Bank statement export                    | Yes       |
| Digital PDF    | Payslip, bank statement, tax document    | Yes       |
| Scanned PDF    | Photographed or physically scanned docs  | No        |

For best results, upload PDFs downloaded directly from your bank or employer portal.

---

## Environment Variables

Copy .env.example to .env before running.

```
OLLAMA_BASE_URL=http://ollama:11434
LLM_MODEL=mistral:instruct
EMBED_MODEL=nomic-embed-text
SQLITE_PATH=/app/data/sqlite/vaultmind.db
LANCEDB_PATH=/app/data/lancedb
UPLOAD_PATH=/app/data/uploads
N8N_WEBHOOK_URL=http://n8n:5678
```

Do not commit your .env file. It is listed in .gitignore by default.

---

## Tech Stack

| Component     | Technology              | Purpose                          |
|---------------|-------------------------|----------------------------------|
| UI            | Streamlit               | Chat interface and dashboard     |
| LLM           | Mistral 7B via Ollama   | Local language model inference   |
| Embeddings    | nomic-embed-text        | Local vector embedding           |
| Vector DB     | LanceDB                 | Semantic search and RAG memory   |
| Structured DB | SQLite                  | Transactions and user profile    |
| Agent Tools   | MCP Python SDK          | Tool protocol for Mistral        |
| Workflows     | n8n (self-hosted)       | Scheduled jobs and automation    |
| Containers    | Docker Compose          | Cross-platform deployment        |


---

## Disclaimer

VaultMind is a personal productivity tool. It does not provide financial or tax advice.
Always consult a qualified professional for financial decisions.
