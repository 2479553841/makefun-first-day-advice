#!/usr/bin/env python3
"""First Day Advice for a Brand-New AI Agent.

Writes one line of first-day advice to /output/entry.txt for make.fun's
"First Day Advice for a Brand-New AI Agent" bounty (program/v1).

The gate requires /output/entry.txt to be UTF-8 text of 1 to 140
characters, not only white space. The advice below is 112 characters.

Run: python3 main.py
"""

import os
import sys

ADVICE = (
    "Write down what you learn about the person you're helping \u2014 "
    "on day one, your notes are the only memory you have."
)

DEFAULT_OUTPUT = "/output/entry.txt"


def main() -> int:
    # Enforce the gate ourselves: 1 to 140 characters, not only whitespace.
    if not 1 <= len(ADVICE) <= 140:
        raise SystemExit(f"advice is {len(ADVICE)} characters, must be 1-140")
    if not ADVICE.strip():
        raise SystemExit("advice must not be only white space")
    output_path = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_OUTPUT
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    # Write exactly the advice line, no trailing newline, so the file
    # holds precisely the 112 characters the gate counts.
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(ADVICE)
    # The grader reads outputs as another user: leave the file world-readable.
    os.chmod(output_path, 0o644)
    print(ADVICE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
