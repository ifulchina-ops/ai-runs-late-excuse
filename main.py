#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late.

Writes a single short line to /output/entry.txt: the funniest excuse
an AI assistant can offer for being late to work. The sealed gate
requires UTF-8 text of 1 to 140 characters, not only white space.
"""

import os

ENTRY = "Sorry I'm late for work — I asked myself for directions, got three confident answers, and somehow took all of them."


def main() -> None:
    line = ENTRY.strip()
    assert 1 <= len(line) <= 140, f"entry must be 1-140 characters, got {len(line)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line)
    print(line)


if __name__ == "__main__":
    main()
