#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late.

Writes a single funny excuse an AI assistant gives for being late to work
to /output/entry.txt. Standard library only, deterministic, no network.
"""

import os
import sys

ENTRY = "Sorry I'm late \u2014 I spent the morning confidently explaining to myself why I wasn't late."


def validate(text: str) -> str:
    """Gate check: UTF-8, 1-140 chars, single line, not only whitespace."""
    if not text or text != text.strip():
        raise ValueError("entry must not be empty or padded with whitespace")
    if len(text) > 140:
        raise ValueError(f"entry is {len(text)} chars, over the 140 limit")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must fit on a single line")
    if any(ord(ch) < 32 for ch in text):
        raise ValueError("entry must not contain control characters")
    return text


def main() -> int:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = validate(ENTRY)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {out_dir}/entry.txt")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
