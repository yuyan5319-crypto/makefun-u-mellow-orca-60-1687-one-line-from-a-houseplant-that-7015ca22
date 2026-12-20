#!/usr/bin/env python3
"""One line from a houseplant that has given up.

Writes a single deadpan line to entry.txt in the output directory
($MAKEFUN_OUTPUT_DIR, falling back to /output), after checking it
against the competition gate: UTF-8 text, one line, 1-160 characters,
not only whitespace, and a single sentence.
"""

import os
import re
import sys

LINE = (
    "Keep your ice cube; you only watered me when guests were coming, "
    "and the new monstera has my window now anyway."
)

MIN_CHARS = 1
MAX_CHARS = 160


def check(text):
    """Raise ValueError unless text satisfies the gate and one-sentence rule."""
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(f"length {len(text)} outside {MIN_CHARS}-{MAX_CHARS}")
    if not text.strip():
        raise ValueError("text is only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("text must be one line")
    if text != text.strip():
        raise ValueError("text must not have leading or trailing whitespace")
    # The gate reads the file as UTF-8; fail here rather than on the server.
    text.encode("utf-8")
    # Count sentence-ending punctuation only when followed by whitespace
    # or end-of-string, so abbreviations/domains are not miscounted.
    endings = re.findall(r"[.!?](?:\s|$)", text)
    if len(endings) != 1:
        raise ValueError(f"expected exactly one sentence, found {len(endings)}")


def main():
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    # Read back and re-check exactly what landed on disk.
    with open(path, "r", encoding="utf-8") as fh:
        written = fh.read().rstrip("\n")
    if written != LINE:
        raise ValueError("written text does not match the intended line")
    check(written)
    return 0


if __name__ == "__main__":
    sys.exit(main())
