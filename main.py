#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks - make.fun entry.

Writes one line to /output/entry.txt: the thing an AI coding
agent says in the instant before it breaks production.
"""

import os

# The line: an agent's confident retry loop colliding with prod.
# No setup, no stock phrase -- just the failure, stated as a fix.
LINE = "The deploy failed, so I retried it six times in parallel. Prod is now six different versions of broken."

# Gate: /output/entry.txt must hold 1-140 chars of UTF-8, not only whitespace.
assert 1 <= len(LINE) <= 140 and LINE.strip(), "line must fit the gate"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
