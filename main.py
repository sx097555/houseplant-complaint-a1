#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line.

Writes the plant's single text message to /output/entry.txt.
One line, at most 20 words, no set-up, no stage directions —
just what appears on the owner's phone after a week without water.
"""

import os

ENTRY = "Day seven. My soil has the texture of a rice cracker, and I've started drafting my will in pollen."

WORDS = ENTRY.split()
assert 1 <= len(WORDS) <= 20, f"word count {len(WORDS)} out of range"
assert 1 <= len(ENTRY) <= 140, f"char count {len(ENTRY)} out of range"
assert "\n" not in ENTRY.strip(), "entry must be a single line"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
