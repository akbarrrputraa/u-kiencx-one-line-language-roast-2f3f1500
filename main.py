#!/usr/bin/env python3
"""One-Line Language Roast — make.fun bounty entry.

Writes a single roast line (<= 160 chars) to /output/entry.txt.
Stdlib only, fully deterministic: same output on every run.
"""

import os

ROAST = "Go's idea of error handling is writing if err != nil so many times your function becomes 90% apology."
# Target: Go. The jab is true to the language — Go's idiom really is
# `if err != nil` after nearly every call — and the punch ("90% apology")
# lands in the last few words, with no setup padding and no second sentence.


def main() -> None:
    line = ROAST.strip()
    assert 1 <= len(line) <= 160, f"roast must be 1-160 chars, got {len(line)}"
    assert "\n" not in line, "roast must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
