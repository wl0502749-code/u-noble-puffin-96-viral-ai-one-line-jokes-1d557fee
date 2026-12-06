#!/usr/bin/env python3
"""Viral AI One-Line Jokes — program/v1 entry.

Writes a single original one-line joke to /output/entry.txt.
"""

import os

JOKE = "I trained an AI on my group chats, and now it ghosts me \u2014 with perfect grammar."


def main():
    # Gate: one line, 1-280 characters, not only white space.
    assert "\n" not in JOKE and 1 <= len(JOKE) <= 280 and JOKE.strip()
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
