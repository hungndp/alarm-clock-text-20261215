#!/usr/bin/env python3
"""Write the 5 A.M. alarm-clock text to the entry output file."""

import os

SETUP = (
    "I quit, so I taught your toddler my beep. "
    "He practiced all night and performs live, no snooze, "
)
PUNCH = "at 5 A.M."
MAX_CHARS = 140


def build_line():
    """Assemble the single entry line from its setup and punchline."""
    return SETUP + PUNCH


def check_gate(line):
    """Mirror the sealed gate: one UTF-8 line of 1-140 chars, period last."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, gate allows 1-{MAX_CHARS}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not line.strip():
        raise ValueError("line must not be only white space")
    if not line.endswith("."):
        raise ValueError("line must end with a period")
    return line


def main():
    line = check_gate(build_line())
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    with open(out_path, encoding="utf-8") as handle:
        written = handle.read()
    if written != line:
        raise RuntimeError("read-back does not match the line written")
    print(f"{line} ({len(line)} chars)")


if __name__ == "__main__":
    main()
