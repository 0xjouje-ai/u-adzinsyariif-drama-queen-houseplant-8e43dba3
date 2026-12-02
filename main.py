#!/usr/bin/env python3
"""Drama Queen Houseplant — make.fun bounty entry.

Writes one short funny line in the voice of a neglected houseplant
to /output/entry.txt. Deterministic: no input, no network, no randomness.
"""

import os

ENTRY = (
    "Day 47 without water. I have started drinking my own leaves. "
    "Tell the fern she was right about you \u2014 and that I forgive her, not you."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
