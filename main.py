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

# Output path, overridable via env so the entry can be run locally
# without write access to /output (e.g. HOUSEPLANT_OUTPUT=./entry.txt).
OUTPUT_PATH = os.environ.get("HOUSEPLANT_OUTPUT", "/output/entry.txt")


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH) or ".", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
