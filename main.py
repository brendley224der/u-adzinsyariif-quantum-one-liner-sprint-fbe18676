#!/usr/bin/env python3
"""Quantum One-Liner Sprint (make.fun).

Writes exactly one funny line to /output/entry.txt: something a quantum
computer would say. Pure stdlib, deterministic -- the same line every run.
"""
import os

LINE = "I'm not indecisive; I'm quantum. I made every choice at once and let the universe collapse into the one you're reading."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
