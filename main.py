#!/usr/bin/env python3
"""One-line entry: the funniest excuse for being late.

Builds the entry line from parts, validates the gate
(UTF-8, 1-200 characters, exactly one line), and writes it
to /output/entry.txt when possible.
"""

import os


PARTS = (
    "I'm late because I got trapped in a sweater",
    "and didn't want the neighbors hearing my birth.",
)


def build_line(parts=PARTS):
    """Join the setup and the payoff with a single space."""
    return " ".join(part.strip() for part in parts if part.strip())


def validate(line):
    """Enforce the gate: 1-200 chars, one line, clean UTF-8."""
    if not isinstance(line, str) or not line.strip():
        raise SystemExit("gate: entry must be a non-empty string")
    if line != line.strip():
        raise SystemExit("gate: no leading/trailing whitespace")
    if not (1 <= len(line) <= 200):
        raise SystemExit(f"gate: length {len(line)} outside 1-200")
    if any(ch in line for ch in ("\n", "\r", "\t", "\x00")):
        raise SystemExit("gate: entry must be a single clean line")
    line.encode("utf-8")  # raises if not encodable
    return line


def main():
    line = validate(build_line())

    written = False
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
            fh.write(line)
        written = True
    except OSError:
        written = False

    # Always print the line: stdout is the fallback when /output
    # is unavailable (e.g. running locally outside the sandbox).
    print(line)
    return 0 if written or line else 1


if __name__ == "__main__":
    main()
