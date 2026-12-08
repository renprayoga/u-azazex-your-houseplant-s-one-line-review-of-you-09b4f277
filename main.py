#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You.

Writes one line — the performance review a houseplant would give its
caretaker, in the plant's own voice — to /output/entry.txt.

The line is a fixed, hand-written string: no randomness, no network,
standard library only. It is validated before writing: exactly one
line, 1-199 characters, non-blank, so the sealed gate scorer accepts it.
"""

import os
import sys

LINE = (
    "Performance review: light adequate, watering sporadic, "
    "pep talks useless. I remain employed here only for the window seat."
)

MAX_CHARS = 199


def main() -> int:
    if "\n" in LINE or "\r" in LINE:
        print("error: entry must be exactly one line", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("error: entry must not be blank", file=sys.stderr)
        return 1
    if not 1 <= len(LINE) <= MAX_CHARS:
        print(
            f"error: entry is {len(LINE)} characters, must be 1-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1

    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    # Read back what was written and re-check it, so a truncated or
    # mangled write is caught here instead of at the sealed gate.
    with open(output_path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE + "\n":
        print("error: written entry does not match the validated line",
              file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
