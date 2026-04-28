"""Clean a simple AI chat log into Markdown sections.

The script is intentionally conservative: it preserves original user and
assistant text while normalizing turn boundaries for later RAG ingestion.
"""

from __future__ import annotations

import argparse
from pathlib import Path


def clean_chatlog(text: str) -> str:
    lines = [line.rstrip() for line in text.splitlines()]
    output: list[str] = [
        "---",
        "source_type: chat",
        "tags:",
        "  - ai-chat",
        "  - rag",
        "---",
        "",
        "# Cleaned AI Chat Log",
        "",
    ]

    turn = 0
    for line in lines:
        stripped = line.strip()
        if not stripped:
            continue
        lower = stripped.lower()
        if lower.startswith("user:"):
            turn += 1
            output.extend([f"## Turn {turn}", "", "**User**", "", stripped[5:].strip(), ""])
        elif lower.startswith("assistant:"):
            output.extend(["**Assistant**", "", stripped[10:].strip(), ""])
        elif lower.startswith("system:"):
            output.extend(["**System**", "", stripped[7:].strip(), ""])
        else:
            output.extend([stripped, ""])

    return "\n".join(output).strip() + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description="Clean an AI chat log into Markdown.")
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()

    text = args.input.read_text(encoding="utf-8")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(clean_chatlog(text), encoding="utf-8")


if __name__ == "__main__":
    main()

