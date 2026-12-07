#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase.

Writes a single brutally honest, funny roast line to /output/entry.txt.
Deterministic: no randomness, no network, no clock.
"""
import os

LINE = (
    "Your codebase has a 1,400-line function called doEverything, and "
    "honestly, it does \u2014 including the part that silently deletes "
    "the production database."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
