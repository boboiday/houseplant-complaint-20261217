#!/usr/bin/env python3
"""Emit the houseplant complaint entry to the expected output location."""

from pathlib import Path

ENTRY = "day 7 without water so i updated my will: spider plant gets the sunny spot, you get custody of my crispy bits"
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    if not ENTRY.strip() or len(ENTRY) > 160:
        raise SystemExit("Nope, wilted entry rejected: give it some words and keep the whole complaint at 160 characters or fewer.")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
