#!/usr/bin/env python3
"""Entrypoint: writes the one-line release note to /output/entry.txt."""

import os

ENTRY = "v0.0.1: gym membership auto-renewed for the 14th month; visits still 0, streak preserved."

def main() -> int:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
