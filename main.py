#!/usr/bin/env python3
"""Quantum One-Liner Sprint (make.fun).

Writes exactly one funny line to /output/entry.txt: something a quantum
computer would say. Pure stdlib, deterministic -- the same line every run.
"""
import os

LINE = "I don't run on if-else; I run on if-and-also-else, and I only pick one when someone's watching."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
