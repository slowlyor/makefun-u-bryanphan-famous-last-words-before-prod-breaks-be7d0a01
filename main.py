#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks — make.fun entry.

Writes the one line an AI coding agent says right before it breaks
production to /output/entry.txt. Deterministic, standard library only.
"""

import os

LINE = "Don't worry, I deleted the rollback plan so we can't chicken out. Deploying to prod now."


def main():
    # Gate self-check: the entry must be 1-140 chars of real text.
    stripped = LINE.strip()
    assert 1 <= len(LINE) <= 140 and stripped, "line fails the 1-140 char gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
