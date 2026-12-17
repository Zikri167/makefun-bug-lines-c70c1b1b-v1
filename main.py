"""Emit a single bug-report subject line whose reporter caused the problem.

The program is deterministic and offline: it validates the fixed line,
then writes it as UTF-8 with no trailing newline.
"""

import os

LINE = "BUG: My auto-reply said 'Sounds great!' to my layoff notice -- I set it before my nap"


def validate(line):
    """Reject anything that is not one clean, printable ASCII line."""
    if not 1 <= len(line) <= 200:
        raise ValueError("line length must be between 1 and 200 characters")
    if any(char in line for char in "\n\r\t"):
        raise ValueError("line must be a single line without tabs")
    if line != line.strip():
        raise ValueError("line must not have leading or trailing padding")
    if not line.isascii() or not line.isprintable():
        raise ValueError("line must be printable ASCII")


def main():
    validate(LINE)
    target = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
