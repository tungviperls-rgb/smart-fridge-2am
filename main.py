#!/usr/bin/env python3
"""Write the smart fridge's 2 AM family group-chat message to entry.txt.

The entry is one short sentence from the fridge itself: a witness report
after the fourth door opening, with a named culprit, an exact time, and
concrete evidence left behind in an empty container.
"""

import os
import stat
from pathlib import Path

ENTRY = (
    "Family, 2:13 AM, fourth opening: Ben ate Mom's labeled lasagna "
    "and wrote 'still here' on the empty tub. I keep food cold, not secrets."
)

MAX_LENGTH = 175
SENTENCE_ENDINGS = (".", "!", "?")


def validate(text):
    """Check the entry against the competition's one-line gate."""
    if not text or text != text.strip():
        raise ValueError("entry must not be empty or padded with spaces")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    if len(text) > MAX_LENGTH:
        raise ValueError("entry exceeds the character limit")
    if len(text.encode("utf-8")) > MAX_LENGTH:
        raise ValueError("entry exceeds the byte limit")
    if not text.endswith(SENTENCE_ENDINGS):
        raise ValueError("entry must end with sentence punctuation")
    return text


def main():
    text = validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(text + "\n", encoding="utf-8")
    os.chmod(output_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
