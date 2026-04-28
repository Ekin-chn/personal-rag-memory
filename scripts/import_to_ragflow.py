"""Prepare JSONL payloads for RAGFlow-style document import.

This public scaffold does not call a live RAGFlow API by default. It creates a
JSONL file that can be reviewed before private documents are uploaded.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def build_record(path: Path, root: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    return {
        "title": path.stem,
        "source_path": str(path.relative_to(root)).replace("\\", "/"),
        "source_type": "markdown",
        "content": text,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Create a JSONL import payload.")
    parser.add_argument("input_dir", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()

    records = [
        build_record(path, args.input_dir)
        for path in sorted(args.input_dir.rglob("*.md"))
        if path.is_file()
    ]

    args.output.write_text(
        "\n".join(json.dumps(record, ensure_ascii=False) for record in records) + "\n",
        encoding="utf-8",
    )
    print(f"wrote {len(records)} records to {args.output}")


if __name__ == "__main__":
    main()

