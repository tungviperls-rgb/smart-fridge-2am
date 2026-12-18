#!/usr/bin/env python3
"""Write the smart-fridge 2 AM contest entry to entry.txt.

The entry is a single sentence: the message a smart fridge sends to the
family group chat after the fourth door opening at 2 AM. The contest gate
is 1-180 characters; this script enforces a stricter 175-character and
175-byte ceiling so the entry always keeps a safety margin.
"""

import os
import stat
from pathlib import Path

ENTRY = (
    "Family, one-star review for Ben's fourth 2:07 AM visit: "
    "40 seconds staring, Dad's last pudding gone, door left open "
    "\u2014 would not refrigerate again."
)

MAX_CHARS = 175
MAX_BYTES = 175


def validate(entry: str) -> None:
    """Raise ValueError unless the entry is one short line within budget."""
    if not entry:
        raise ValueError("entry must not be empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if entry != entry.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    char_count = len(entry)
    if char_count > MAX_CHARS:
        raise ValueError(f"entry is {char_count} characters, limit {MAX_CHARS}")
    byte_count = len(entry.encode("utf-8"))
    if byte_count > MAX_BYTES:
        raise ValueError(f"entry is {byte_count} UTF-8 bytes, limit {MAX_BYTES}")


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY + "\n", encoding="utf-8")
    output_path.chmod(stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    # Read back and verify: the file on disk must be exactly the validated
    # entry, so a truncated or corrupted write fails loudly instead of
    # silently submitting the wrong text.
    written = output_path.read_text(encoding="utf-8")
    if written != ENTRY + "\n":
        raise RuntimeError(f"verification failed: {output_path} content mismatch")
    validate(written.rstrip("\n"))
    print(
        f"wrote {output_path} "
        f"({len(ENTRY)} characters, {len(ENTRY.encode('utf-8'))} UTF-8 bytes)"
    )


if __name__ == "__main__":
    main()
