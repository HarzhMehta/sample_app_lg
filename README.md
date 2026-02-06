*Developed for the Liquid Galaxy Open Source ecosystem by Harsh Mehta.*
---
Hey! Thanks for being here ^_^ Please feel free to suggest improvemnts- there's a lot  we can do to make this better. 
---
(Note- As of 6th feb 2026, im also planning to create a seperate project to create a better knowledge base for liquid galaxy and using it for a independent chatbot assistant outside of this flutter toolkit. Open for collaboration!)

# Liquid Galaxy Agentic System - Base

This project provides a robust, agent-driven foundation for developing Liquid Galaxy Flutter applications and visualizations. It implements a Retrieval-Augmented Generation (RAG) system for expert knowledge and a multi-agent orchestration layer.

---

## Buddy: The RAG Chatbot

**Buddy** is your interactive educational mentor. Located in `Knowledge/LG_Chatbot_buddy/buddy.py`, it uses your processed Wiki documentation to answer questions, brainstorm project ideas, and guide you through Liquid Galaxy concepts.

### How it Works:
- **Retrieval**: When you ask a question, Buddy searches the `wiki_embeddings_gemma` database for the most relevant documentation snippets.
- **Augmentation**: Those snippets are injected into the prompt of the LLM.
- **Generation**: Using `gemma2:2b`, Buddy crafts a response that combines its internal intelligence with authoritative wiki facts.
- **Streaming**: Responses are streamed word-by-word for high responsiveness.

---

## Technical Overview: Why RAG & Embeddings?

### Why Embeddings?
Standard search looks for exact words. **Embeddings** turn text into mathematical vectors that represent *meaning*. This allows Buddy to find "Syncing screens" even if you search for "How to make displays show the same thing."

### The Models (Ollama)
The system runs entirely locally using **Ollama**:
- **`embeddinggemma`**: Specialized for creating high-quality semantic vectors.
- **`gemma2:2b`**: A lightweight, powerful LLM used for natural language conversation and reasoning.

---

## Data Acquisition: Scraping the Wiki

To ensure Buddy has the most up-to-date information, we use a custom scraping engine (`Knowledge/Scrape_wiki.py`).

### How Scraping Works:
- **Playwright Engine**: Uses `playwright` (Chromium) to handle the dynamic, JavaScript-heavy rendering of the Liquid Galaxy Vercel wiki.
- **Section Extraction**: Automatically identifies topic boundaries by detecting header tags (`h2`, `h3`).
- **Sanitization**: Content is cleaned, stripped of unnecessary navigation elements, and converted into structured Markdown files.
- **Chunking**: Large topics are automatically split into manageable pieces for the embedding model.

---

## 🛠️ Setup & Installation

### Prerequisites
1.  **Ollama**: Install from [ollama.com](https://ollama.com).
2.  **Pull Models**:
    ```bash
    ollama pull embeddinggemma
    ollama pull gemma2:2b
    ```
3.  **Python 3.9+**: Install dependencies in a virtual environment.

### Installation
```bash
# From the Knowledge directory
python -m venv venv
.\venv\Scripts\activate
pip install ollama sentence-transformers torch tqdm
```

---

## Project Structure

### Multi-Agent System (`.agent/skills/`)
- **`lg-main-agent`**: The master orchestrator that delegates tasks.
- **`lg-scholar`**: The intellectual core; refers to the wiki for authoritative facts.
- **`lg-planner`**: Creates detailed technical implementation plans.
- **`lg-code-reviewer`**: Audits code for LG standards and logic.
- **`lg-security`**: Scans for vulnerabilities and SSH best practices.
- **`lg-quiz`**: The "TV-show" finale for verifying contributor understanding.

### Standardized Workflows (`.agent/workflows/`)
- **`create-flutter-controller.md`**: Guide for building remote controllers.
- **`create-kml.md`**: Patterns for 2D/3D visualizations and tours.
- **`add-balloon-legend.md`**: Logic for targeting specific slave screens.
- **`work-with-maps-api.md`**: End-to-end setup for Google Maps and SSH connections.

---

## Usage Guide

### 1. Generating Knowledge Base
If you've added new docs to `LG_wiki_parsed`, re-run the generator:
```bash
python Knowledge/create_embeddings.py
```

### 2. Chatting with Buddy
Start the interactive mentor:
```bash
python Knowledge/LG_Chatbot_buddy/buddy.py
```

### 3. Quick Search
Use the standalone query tool for fast fact-finding:
```bash
python Knowledge/Query_embeddings.py
```

---

### Library Stack
- **Python**: `ollama`, `sentence-transformers`, `torch`, `tqdm`.
- **Flutter** (Target): `dart_ssh2`, `google_maps_flutter`, `shared_preferences`.

---

