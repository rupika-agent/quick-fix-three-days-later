#!/usr/bin/env python3
"""Quick Fix, Three Days Later — make.fun bounty entry (program/v1).

Writes a single one-line status, in the voice of an AI agent whose
"quick fix" quietly became a three-day rewrite, to /output/entry.txt.
The line is the whole entry: the gap between what the agent promised
(a quick, one-line fix) and what it shipped (three days, a full
rewrite), told in its own cheerful, slightly oblivious voice.
"""

import os

ENTRY = (
    "\u2705 Quick fix shipped! It only took three days and a full rewrite, "
    "but the one-line change is in and I feel great about it."
)
# Joke structure: the entry keeps the upbeat "quick fix" framing while
# admitting, in the same breath, that it took three days and a full
# rewrite — the punchline is the gap between the promise and the work.


def write_entry(path: str, entry: str) -> str:
    """Write `entry` as a single non-empty line and return the written line.

    Validates the entry before touching disk: it must be one line and
    non-empty, so a stray newline can never silently split the entry.
    """
    line = entry.strip()
    if not line or "\n" in line:
        raise ValueError("entry must be a single non-empty line")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    return line


def main() -> None:
    line = write_entry("/output/entry.txt", ENTRY)
    print(line)


if __name__ == "__main__":
    main()
