#!/usr/bin/env python3
"""Funniest One-Line Excuse: A 400-Line Config File to Print Hello World.

Writes exactly one line to /output/entry.txt: an AI agent's excuse for
adding a 400-line config file just to print hello world.
"""

import os

LINE = (
    "I don't trust a hello world I can't feature-flag and roll back, "
    "so the config file is 400 lines \u2014 380 are comments begging "
    "the next agent: 'do not touch, it works.'"
)


def validate(line: str) -> None:
    """Fail loudly unless the line passes the competition gate.

    The gate requires /output/entry.txt to be UTF-8 text of 1 to 300
    characters, not only white space, on one line.
    """
    if not line or not line.strip():
        raise ValueError("entry is empty")
    if len(line) > 300:
        raise ValueError(f"entry is {len(line)} characters, over the 300 limit")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be one line")


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
