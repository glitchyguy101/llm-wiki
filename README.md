# Wiki-LLM

An agentic, self-maintaining Markdown knowledge base powered by LLMs (inspired by Andrej Karpathy's *LLM Wiki*). It reads raw files, searches the web, runs Python, and organizes notes into an interlinked `/wiki` through a real-time web UI.

---

## Quick Start

### Windows (Easiest)
```bash
start.bat
```
This creates `.env` from `.env.example` if missing, installs dependencies, and starts the server.

### Manual Setup
```bash
pip install -r requirements.txt
cp .env.example .env
# Add your GEMINI_API_KEY in .env
python agent/server.py
```

Open **http://localhost:8000** in your browser.

---

## Project Structure

```
WiKi-LLM/
├── agent/
│   ├── agent.py       # Gemini agentic loop
│   ├── server.py      # FastAPI + WebSocket server
│   └── tools.py       # Wiki, raw, clippings, skills, Python & search tools
├── ui/
│   ├── index.html     # Chat, Wiki Files, and Knowledge Base tabs
│   ├── app.js         # WebSocket streaming & UI logic
│   └── style.css      # Styling
├── wiki/              # Auto-maintained Markdown knowledge base
├── raw/               # Source documents (read-only)
├── Clippings/         # Extracted excerpts & notes
├── Skills/            # Reusable skill files
├── requirements.txt
├── start.bat
└── .env.example
```

---

## What It Can Do

- **Agent Chat**: Streams reasoning, tool calls, and answers over WebSocket (`/ws`).
- **Wiki Management**: Lists, reads, writes, appends, searches, and deletes notes in `wiki/`.
- **Source & Skill Lookup**: Reads and searches `raw/`, `Clippings/`, and `Skills/`.
- **Web Search & Python**: Searches the web via SerpAPI (`SERPAPI_KEY`) and runs Python snippets.
- **Web UI**: Chat with the agent, browse `wiki/` files, and search Knowledge Base cards.

---

## `dev` Branch Summary

Optimizations made on `dev`:
- **Faster, non-blocking agent** (`agent/agent.py`): Caches the Gemini client and tool definitions, and runs API/tool calls in worker threads (`asyncio.to_thread`).
- **Cleaner, safer tools** (`agent/tools.py`): Deduplicated file helpers, blocked path traversal (`../`), enabled Markdown skill discovery, capped search output, and added safe tool error handling.
- **Faster server & UI** (`agent/server.py`, `ui/app.js`): Added `GET /api/wiki?include_meta=true` so the Knowledge Base loads in one request instead of one request per file, switched cards to event delegation, and guarded WebSocket reconnects.
- **Updated setup** (`requirements.txt`, `start.bat`, `.env.example`): Switched to `google-genai` + `serpapi` and added an environment template.
