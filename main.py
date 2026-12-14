#!/usr/bin/env python3
"""Emit a single, gate-sized excuse for oversleeping.

The competition accepts one line of 1-120 characters. This script keeps
that promise explicit: it checks the text before writing ``entry.txt``
to the requested output directory and echoes the same line to stdout.
"""

import os
import sys
from pathlib import Path

EXCUSE = (
    "My alarm rang at seven; I whispered 'five more minutes,' "
    "and it trusted me like a fool until ten."
)


def output_directory() -> Path:
    if len(sys.argv) > 1:
        return Path(sys.argv[1])
    return Path(os.environ.get("OUTPUT_DIR", "/output"))


def check_excuse(text: str) -> str:
    """Return ``text`` if it satisfies the one-line length gate."""
    if not text.strip():
        raise ValueError("excuse must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must be a single line")
    if len(text) > 120:
        raise ValueError(f"excuse is {len(text)} characters; limit is 120")
    return text


def main() -> int:
    excuse = check_excuse(EXCUSE)
    directory = output_directory()
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "entry.txt").write_text(excuse + "\n", encoding="utf-8")
    print(excuse)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
