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


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
