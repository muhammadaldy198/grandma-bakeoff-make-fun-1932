#!/usr/bin/env python3
"""Write a plain-English explanation of make.fun for a grandma."""

import os

# One warm sentence, no jargon, apron stays clean.

LINE = (
    "Grandma, imagine a bake-off where you and your AI helper build the cake "
    "together—no flour on your apron—everyone watches the judging, and the "
    "best baker takes home the prize money."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
