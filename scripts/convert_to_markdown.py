"""Normalize text-like files into Markdown for knowledge base ingestion."""

from __future__ import annotations

import argparse
from pathlib import Path


def normalize_markdown(text: str, title: str) -> str:
    lines = [line.rstrip() for line in text.replace("\r\n", "\n").split("\n")]
    compact: list[str] = []
    previous_blank = False

    for line in lines:
        blank = not line.strip()
        if blank and previous_blank:
            continue
        compact.append(line)
        previous_blank = blank

    body = "\n".join(compact).strip()
    if not body.startswith("# "):
        body = f"# {title}\n\n{body}"
    return body + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description="Normalize a text file into Markdown.")
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()

    text = args.input.read_text(encoding="utf-8")
    markdown = normalize_markdown(text, args.input.stem)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(markdown, encoding="utf-8")


if __name__ == "__main__":
    main()

