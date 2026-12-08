#!/usr/bin/env python3
"""One sentence that makes a stranger smile.

Writes a single warm sentence to /output/entry.txt.
"""

import os

SENTENCE = (
    "Your smile just made a total stranger's day better \u2014 and "
    "the best part is, you'll never even know you did it."
)


def main() -> None:
    text = SENTENCE.strip()
    if not 1 <= len(text) <= 280:
        raise ValueError(f"sentence must be 1-280 chars, got {len(text)}")
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
