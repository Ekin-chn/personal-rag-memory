# Personal RAG Memory

Personal RAG Memory is a public, sanitized project scaffold for a personal knowledge base and AI conversation memory system. It combines RAGFlow, Obsidian, OpenClaw, Claude Code, and LLMWiki to turn daily AI conversations, web articles, project documents, and ideas into reusable knowledge assets.

The project is designed around three practical problems:

- Large language models can hallucinate when they answer without grounded source material.
- Long-running work is limited by context window size and repeated token spending.
- Useful AI conversations are often lost after a single chat session.

## Project Goals

- Preserve original conversation logs, including user messages and AI replies.
- Preserve derived notes created during the conversation, such as summaries, task notes, knowledge cards, and action items.
- Clean raw files into LLM-readable Markdown or JSONL before they enter the knowledge base.
- Use RAGFlow chunking, embedding, retrieval, and source citation to reduce hallucination.
- Use Obsidian to maintain long-term notes, backlinks, tags, and topic indexes.
- Use LLMWiki to turn high-value notes into thematic knowledge pages.

## Stack

| Layer | Tool | Role |
| --- | --- | --- |
| Capture | OpenClaw | Collect ideas, articles, websites, project notes, and chat logs |
| Preprocessing | Python scripts | Clean raw input and convert it to LLM-friendly Markdown/JSONL |
| RAG | RAGFlow | Chunking, vector search, grounded question answering, source citation |
| Notes | Obsidian + Claude Code | Long-term note structure, backlinks, tags, and topic indexes |
| Automation | Claude Code + OpenClaw | Maintain scripts, ingestion workflow, and knowledge structure |
| Compounding | LLMWiki | Convert high-value notes into topic pages for long-term reuse |

## Workflow

```mermaid
flowchart LR
    A["Raw inputs: chats, web pages, PDFs, Markdown, project docs"] --> B["OpenClaw collection"]
    B --> C["Cleaning and conversion scripts"]
    C --> D["Structured Markdown / JSONL"]
    D --> E["RAGFlow knowledge base"]
    E --> F["Grounded Q&A with source references"]
    D --> G["Obsidian notes"]
    G --> H["LLMWiki topic pages"]
    F --> I["New summaries, decisions, action items"]
    I --> C
```

## Current Status

- Chat log cleaning demo is included in `scripts/clean_chatlog.py`.
- HTML-to-Markdown demo is included in `scripts/clean_webpage.py`.
- Generic Markdown normalization is included in `scripts/convert_to_markdown.py`.
- RAGFlow import payload preparation is included in `scripts/import_to_ragflow.py`.
- Obsidian templates are included under `obsidian/templates/`.
- Sanitized examples are included under `examples/`.

## Repository Scope

This repository is a public proof-of-work scaffold. It intentionally excludes private knowledge base content, real AI chat logs, API keys, account screenshots, and personal documents. Screenshots for applications should be redacted before publishing.

## Example Commands

Clean a chat log:

```bash
python scripts/clean_chatlog.py examples/raw/sample-chat.md examples/processed/sample-chat.cleaned.md
```

Convert a web page HTML file to Markdown:

```bash
python scripts/clean_webpage.py examples/raw/sample-article.html examples/processed/sample-article.cleaned.md
```

Prepare RAGFlow import payloads:

```bash
python scripts/import_to_ragflow.py examples/processed ragflow_payload.jsonl
```

## Application Description

I am building a personal knowledge base and conversation memory system based on RAGFlow, Obsidian, OpenClaw, Claude Code, and LLMWiki. It is used to solve hallucination, limited context windows, and poor reuse of historical conversations in long-term AI workflows.

The system stores raw user prompts and AI replies, and also stores derived artifacts generated during interaction, including summaries, task notes, knowledge cards, action items, and revision records. OpenClaw collects ideas, articles, websites, project files, and chat logs. Before ingestion, scripts clean and transform raw files into LLM-readable Markdown or JSONL to reduce repeated token usage. The cleaned files are imported into RAGFlow for chunking, vector search, and source-grounded answers. Obsidian and Claude Code maintain long-term notes, tags, backlinks, and topic indexes. LLMWiki further organizes high-value content into thematic pages so that one-time conversations become reusable knowledge assets.

