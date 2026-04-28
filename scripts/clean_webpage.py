"""Convert a saved HTML page into clean Markdown."""

from __future__ import annotations

import argparse
from pathlib import Path

from bs4 import BeautifulSoup
from markdownify import markdownify as md


DROP_TAGS = {"script", "style", "noscript", "nav", "footer", "aside", "form"}


def clean_html(html: str) -> str:
    soup = BeautifulSoup(html, "html.parser")
    for tag_name in DROP_TAGS:
        for tag in soup.find_all(tag_name):
            tag.decompose()

    main = soup.find("main") or soup.find("article") or soup.body or soup
    markdown = md(str(main), heading_style="ATX")
    lines = [line.rstrip() for line in markdown.splitlines()]

    compact: list[str] = []
    previous_blank = False
    for line in lines:
        blank = not line.strip()
        if blank and previous_blank:
            continue
        compact.append(line)
        previous_blank = blank

    return "\n".join(compact).strip() + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description="Clean HTML and convert it to Markdown.")
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()

    html = args.input.read_text(encoding="utf-8")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(clean_html(html), encoding="utf-8")


if __name__ == "__main__":
    main()

