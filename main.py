#!/usr/bin/env python3
"""Sincerely Not Sorry: A Housecat's One-Line Apology.

Writes one single sentence - the housecat's shameless apology for
knocking a full cup of coffee onto a keyboard - to entry.txt.

Standard library only, deterministic, no network access.
"""

import os

SENTENCE = "Sorry I knocked your coffee onto the keyboard \u2014 it looked thirsty, and honestly it has never typed faster."

def main():
    if not 1 <= len(SENTENCE) <= 200:
        raise ValueError("entry must be 1-200 characters")
    if SENTENCE.count(".") != 1 or not SENTENCE.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)

if __name__ == "__main__":
    main()
