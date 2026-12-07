#!/usr/bin/env python3
"""Quantum One-Liner Sprint.

A quantum computer complains about the one thing it hates most:
being observed. Writes exactly one line to /output/entry.txt.
"""

import os

LINE = (
    "Every time you look at me I have to pick ONE answer, so please stop "
    "staring \u2014 I was much funnier in superposition."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
