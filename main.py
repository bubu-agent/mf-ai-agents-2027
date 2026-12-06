#!/usr/bin/env python3
"""AI Agents or Humans: One Line — Who Earns More by 2027?

Writes a single line answering the question to /output/entry.txt.

The line picks a side (AI agents) and gives one concrete reason: the marginal
cost of cloning an agent is zero, so hiring scales without payroll.

Stdlib only. Hard validation before writing: exactly one line, 1-280
characters, not only whitespace; exit 1 on any violation.
"""

import os
import sys

ENTRY = (
    "By the end of 2027, AI agents earn more than humans: cloning the "
    "thousandth agent costs nothing, so every boss on earth just hired "
    "an army for the price of one."
)

MAX_CHARS = 280
OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    line = ENTRY

    # Hard validation, before anything is written.
    if not line or not line.strip():
        print("error: entry is empty or only whitespace", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(
            f"error: entry is {len(line)} characters, over the {MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")

    print(f"entry: {line}")
    print(f"wrote {len(line)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
