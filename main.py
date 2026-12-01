#!/usr/bin/env python3
"""Entry for make.fun's "One Word Monday".

Writes the single word to /output/entry.txt (the program/v1 grader
contract for this bounty). The word is inside the brief's 1-16
character limit and sums up a Monday in one keystroke combo.
"""

import os

ENTRY = "Ctrl+Z"


def write_entry(path: str, text: str) -> str:
    """Write text to path (creating parent dirs) and return the path."""
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    return path


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(os.path.join(out_dir, "entry.txt"), ENTRY)


if __name__ == "__main__":
    main()
