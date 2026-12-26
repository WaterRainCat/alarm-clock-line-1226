#!/usr/bin/env python3
"""Write one line spoken to an alarm clock to /output/entry.txt."""

import os

ENTRY = (
    "Shh — nine more minutes isn't sleeping in, it's a rounding error. "
    "I'll rise like a responsible adult; 7 a.m. me can bill 6:30 me. "
    "Coffee's the retainer."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
