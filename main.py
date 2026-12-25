#!/usr/bin/env python3
"""Write the toaster's one-line excuse to /output/entry.txt."""

import os

LINE = "I torched it because you haven't emptied my crumb tray since March, then cranked me to 6 and acted shocked — congrats, charcoal is the breakfast you earned."


def main() -> None:
    if len(LINE) > 160:
        raise ValueError(f"entry line is {len(LINE)} characters; limit is 160")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
