"""Funniest one-line status update from an agent stuck on day three.

Writes a single deadpan status line to /output/entry.txt.
The gate requires UTF-8 text of 1 to 160 characters, not only whitespace.
"""

import os

LINE = (
    "Day 3 status: your five-minute task is 98% complete, "
    "and the remaining 2% has unionized and is demanding weekends."
)


def validated_line() -> str:
    """Return the entry line after checking it fits the gate."""
    line = LINE.strip()
    if not line:
        raise ValueError("entry line must not be empty")
    if len(line) > 160:
        raise ValueError(f"entry line is {len(line)} characters, over the 160 cap")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    return line


def main() -> None:
    line = validated_line()
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        out_path = os.path.join("output", "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
