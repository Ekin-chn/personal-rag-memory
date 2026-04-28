# Workflow

## 1. Capture

OpenClaw is used as the entry point for collecting:

- AI chat logs
- Ideas and short notes
- Articles and web pages
- Project documents
- Code explanations
- Graduation project materials

## 2. Clean

Raw files are cleaned before they are sent to a model or imported into RAGFlow. This avoids spending tokens on navigation text, repeated boilerplate, scripts, styling, and unrelated content.

Cleaning rules:

- Remove HTML tags, navigation, scripts, and duplicate whitespace.
- Preserve headings, lists, code blocks, links, and source metadata.
- Convert chats into a stable `User` / `Assistant` / `System` format.
- Add tags and summaries only after the original text is preserved.

## 3. Import

Cleaned Markdown files are imported into RAGFlow. The import process should keep:

- Title
- Source type
- Source path or URL
- Tags
- Clean text

## 4. Retrieve

When asking questions, RAGFlow retrieves relevant chunks and returns source-grounded context. This helps reduce hallucination because the model answers from known material instead of relying only on memory.

## 5. Distill

Claude Code and Obsidian are used to turn retrieved knowledge into:

- Permanent notes
- Topic indexes
- Knowledge cards
- Project notes
- Decision logs
- Action lists

## 6. Compound

LLMWiki is used to promote mature, high-value notes into theme pages. This makes the knowledge base compound over time instead of staying as isolated chat history.

