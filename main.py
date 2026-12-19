#!/usr/bin/env python3
"""Smart fridge group-chat message: one short sentence, 1-180 gate.

The entry is the message a smart fridge sends to the family group chat
after watching someone open its door for the fourth time at 2 AM.
It is printed to stdout and written to entry.txt inside
$MAKEFUN_OUTPUT_DIR when set, otherwise /output. Nothing is written
next to this script. Python 3 standard library only.
"""

import os
import sys

ENTRY = (
    "Family update, 2:14 AM: Maya opened me a fourth time, ate cold "
    "rice with her fingers, and blamed the cat; the cat has an alibi."
)

MAX_CHARS = 175
MAX_BYTES = 175


def validate(entry):
    """Check the entry against the gate; return (chars, bytes)."""
    chars = len(entry)
    size = len(entry.encode("utf-8"))
    if not entry.isascii():
        raise ValueError("entry must be ASCII only")
    if not 1 <= chars <= MAX_CHARS:
        raise ValueError(f"entry is {chars} characters, gate is 1-{MAX_CHARS}")
    if size > MAX_BYTES:
        raise ValueError(f"entry is {size} bytes, gate is at most {MAX_BYTES}")
    if "\n" in entry:
        raise ValueError("entry must be a single line")
    return chars, size


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    chars, size = validate(ENTRY)
    target = output_dir()
    os.makedirs(target, exist_ok=True)
    path = os.path.join(target, "entry.txt")
    with open(path, "w", encoding="ascii", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)
    print(f"({chars} characters, {size} bytes, written to {path})", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
