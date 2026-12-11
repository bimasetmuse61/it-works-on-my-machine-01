#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse.

Writes a single confession-style excuse line to /output/entry.txt.
Standard library only, deterministic, no network, no input files.
"""

import os

LINE = (
    "\u2014 because my laptop's cache was warm, the env var nobody "
    "documented expired at 3 a.m., and the CEO was watching the demo live."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
