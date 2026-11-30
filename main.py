#!/usr/bin/env python3
"""The Solana One-Liner Open — v1 entry.

Writes one line of copy pitching Solana to /output/entry.txt.
Deterministic: the same single line, byte-identical, on every run.
No network, no randomness, no input files.
"""

import os

LINE = (
    "Solana moves money in under a second for less than a cent "
    "\u2014 paying a friend feels like sending a text."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
