#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase.

Writes a single brutally honest, funny roast line to /output/entry.txt.
Deterministic: no randomness, no network, no clock.
"""
import os

SEGMENT_SETUP = "Your codebase has a 1,400-line function called doEverything, and "
SEGMENT_PUNCH = "honestly, it does \u2014 including the part that silently deletes "
SEGMENT_KICKER = "the production database."


def assemble_line() -> str:
    """Assemble the roast line from its three segments."""
    return SEGMENT_SETUP + SEGMENT_PUNCH + SEGMENT_KICKER


LINE = assemble_line()


def validate_line(line: str) -> str:
    """Validate the roast line: non-blank, single line, 1-180 chars."""
    if not line or not line.strip():
        raise ValueError("roast line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("roast line must be a single line")
    if not 1 <= len(line) <= 180:
        raise ValueError(f"roast line must be 1-180 chars, got {len(line)}")
    return line


def main() -> None:
    line = validate_line(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
