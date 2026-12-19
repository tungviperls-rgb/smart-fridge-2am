#!/usr/bin/env python3
"""Smart fridge 2 AM group-chat message (make.fun entry v4).

Prints exactly one short sentence: the message a smart fridge sends to the
family group chat after watching someone open its door for the fourth time
at 2 AM. The same line is written to entry.txt and output.txt in
$MAKEFUN_OUTPUT_DIR when that variable is set, otherwise in the current
working directory.
"""

import os
import sys
import tempfile
from pathlib import Path

ENTRY = (
    'Family update: on Leo\'s fourth visit at 2:06, he whispered "shh" '
    "to me, then took his sister's pudding. I am a fridge, not an accomplice."
)

MAX_CHARS = 180
MAX_BYTES = 180


def check_gate(text: str) -> None:
    """Fail loudly if the entry breaks the competition length gate."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    char_count = len(text)
    byte_count = len(text.encode("utf-8"))
    if char_count > MAX_CHARS:
        raise ValueError(f"entry is {char_count} chars, gate is {MAX_CHARS}")
    if byte_count > MAX_BYTES:
        raise ValueError(f"entry is {byte_count} bytes, gate is {MAX_BYTES}")


def write_atomically(path: Path, content: str) -> None:
    """Write via a temp file in the same directory, then rename into place."""
    fd, tmp_name = tempfile.mkstemp(dir=path.parent, prefix=path.name + ".")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(content)
        # mkstemp creates mode-0600 files; make the result normally readable
        # so a grader running as another user can still open it.
        os.chmod(tmp_name, 0o644)
        os.replace(tmp_name, path)
    except BaseException:
        try:
            os.unlink(tmp_name)
        except OSError:
            pass
        raise


def main() -> int:
    check_gate(ENTRY)

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or Path.cwd())
    output_dir.mkdir(parents=True, exist_ok=True)

    payload = ENTRY + "\n"
    for filename in ("entry.txt", "output.txt"):
        write_atomically(output_dir / filename, payload)

    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
