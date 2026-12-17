#!/usr/bin/env python3
"""Write one short sentence: a smart fridge's 2 AM family group-chat message."""

import os
import stat

ENTRY = (
    "Fourth visit, 2:11 AM: he whispered 'just checking' to the "
    "rotisserie chicken. It still hasn't answered."
)


def validate(text):
    """Check the entry against the competition's hard gate."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    if len(text) > 175:
        raise ValueError("entry exceeds 175 characters")
    if len(text.encode("utf-8")) > 175:
        raise ValueError("entry exceeds 175 UTF-8 bytes")
    if "\t" in text or not text.isprintable():
        raise ValueError("entry must contain only printable characters")
    if text[-1] not in ".!?":
        raise ValueError("entry must end with sentence punctuation")


def main():
    validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    os.chmod(output_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(ENTRY)


if __name__ == "__main__":
    main()
