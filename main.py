"""Missed the 9 AM Call? Best One-Line Excuse Wins.

Writes one believable, funny excuse line to entry.txt in the
output directory named by MAKEFUN_OUTPUT_DIR (default /output).
Standard library only.
"""

import os
from pathlib import Path

LINE = (
    "I joined at 8:59, sat muted in Zoom's waiting room, "
    "and nodded at my own face until 9:47."
)
MIN_CHARS = 1
MAX_CHARS = 120


def validate(text):
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(f"line length {len(text)} outside 1-120")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")
    if text != text.strip():
        raise ValueError("line must not have leading/trailing space")
    if not text.isascii():
        raise ValueError("line must be ASCII only")


def main():
    validate(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(LINE, encoding="ascii")
    read_back = target.read_text(encoding="ascii")
    if read_back != LINE:
        raise ValueError("read-back mismatch")
    validate(read_back)
    print(read_back)
    print(f"{len(read_back)} chars")


if __name__ == "__main__":
    main()
