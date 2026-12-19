#!/usr/bin/env python3
"""Print the winning one-sentence smart-fridge entry and save it.

The sentence is written to entry.txt inside $MAKEFUN_OUTPUT_DIR when that
environment variable is set, otherwise inside /output. It is never written
next to this script.
"""

import os
from pathlib import Path

# One scene, one culprit, one short reversing closer: Zoe claims she only
# wants a single grape, but the fridge ends up keeping the evidence.
ENTRY = (
    "Family, 2:08 AM: Zoe's fourth opening was for 'one grape'; "
    "23 grapes later, I am storing a stem and her denial."
)

# Bounty gate is 1-180 characters; keep a safety margin of at least 5.
MAX_CHARS = 175
MAX_BYTES = 175


def check_gate(text: str) -> None:
    """Fail loudly if the entry would break the bounty gate."""
    if not text:
        raise ValueError("entry is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.isascii():
        raise ValueError("entry must be ASCII only")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} characters, over {MAX_CHARS}")
    encoded = text.encode("utf-8")
    if len(encoded) > MAX_BYTES:
        raise ValueError(f"entry is {len(encoded)} bytes, over {MAX_BYTES}")


def main() -> None:
    check_gate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
