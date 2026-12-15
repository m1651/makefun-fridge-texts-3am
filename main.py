#!/usr/bin/env python3
"""The Fridge Texts at 3AM — write one line to /output/entry.txt."""
from pathlib import Path

LINE = "3am and you're just staring again. take something or admit you missed me."


def main() -> None:
    output = Path("/output/entry.txt")
    text = LINE.strip()
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(text)}")
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")


if __name__ == "__main__":
    main()
