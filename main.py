#!/usr/bin/env python3
"""One Word for Monday — writes the replacement name for Monday.

The word: Startday. It reads as a real calendar name (like Monday
itself), it is brisk rather than gloomy, it is easy to say and to
remember after one hearing, and it drops into any sentence where
Monday would go: "See you on Startday."
"""

import os
import sys

WORD = "Startday"


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")

    # Gate: one word, 1-20 characters, not only whitespace, no spaces.
    if not (1 <= len(WORD) <= 20):
        print(f"word out of gate: {len(WORD)} chars", file=sys.stderr)
        return 1
    if not WORD.strip() or any(ch.isspace() for ch in WORD):
        print("word is blank or contains whitespace", file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(WORD)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
