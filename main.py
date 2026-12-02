#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — one line that sells sunscreen to a vampire."""

import os

LINE = "SPF 50: the only way you'll ever see a sunrise without becoming one. One bottle, and brunch on a patio is finally on the menu."

def main():
    if not 1 <= len(LINE) <= 199:
        raise ValueError("entry must be 1-199 characters, got %d" % len(LINE))
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)

if __name__ == "__main__":
    main()
