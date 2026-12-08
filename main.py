#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula — print the one-line entry.

The entry is a single sentence: a prompt formula that turns the model into
a strict TypeScript compiler with a keyboard — typed code first, no any,
strict null checks, then one example call and the error it would catch.
The line is read from entry.txt, so what prints is exactly what was
submitted.
"""
from pathlib import Path

ENTRY_FILE = Path(__file__).with_name("entry.txt")


def main() -> None:
    entry = ENTRY_FILE.read_text(encoding="utf-8").strip()
    print(entry)


if __name__ == "__main__":
    main()
