#!/usr/bin/env python3
"""Entry program: writes the one-line entry to /output/entry.txt."""

import os

ENTRY = (
    "2/5 stars. He hoards 99 potions for a final boss, then dies to a "
    "tutorial slime because using one item felt wasteful; I respawn, he "
    "calls it strategy."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
