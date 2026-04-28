# Architecture

## Overview

Personal RAG Memory is organized as a small ingestion and knowledge-management pipeline.

1. Capture raw material from chats, websites, PDFs, Markdown files, and project documents.
2. Clean the material into a stable text format.
3. Import the cleaned material into RAGFlow for retrieval.
4. Keep distilled notes in Obsidian.
5. Promote mature notes into LLMWiki pages.

## Data Model

Each knowledge item should keep both raw evidence and derived notes:

| Field | Meaning |
| --- | --- |
| `source_id` | Stable identifier for the source document or chat session |
| `source_type` | `chat`, `webpage`, `pdf`, `markdown`, `project_doc`, or `note` |
| `created_at` | Original creation or capture time |
| `title` | Human-readable title |
| `raw_text` | Sanitized source text |
| `summary` | AI-generated short summary |
| `tags` | Topic and project labels |
| `actions` | Follow-up tasks or decisions |
| `links` | Related notes, source URLs, or project references |

## Retrieval Strategy

RAGFlow is used as the retrieval layer:

- Chunk documents by semantic sections instead of arbitrary large files.
- Preserve source titles and URLs in metadata.
- Ask the model to cite retrieved evidence before generating final answers.
- Keep chat logs and distilled notes separate, so original evidence and interpretation can be compared.

## Privacy Boundary

The public repository contains only a scaffold and sanitized samples. Private data should stay outside Git:

- Real AI conversation logs
- API keys and tokens
- Account screenshots
- School, company, or client documents
- Personal identity information

