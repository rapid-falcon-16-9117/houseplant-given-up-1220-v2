#!/usr/bin/env python3
"""Write the houseplant one-liner entry to entry.txt."""

import os

LINE = (
    "Tom, I kept count: 14 waterings, 3 vacations, 1 replacement orchid. "
    "I give up. Water me by Friday or Priya learns who killed the basil. "
    "\u2014 Fern"
)


def main() -> None:
    # Gate self-check: one line, 1-160 characters, not only whitespace.
    if not (1 <= len(LINE) <= 160) or "\n" in LINE or not LINE.strip():
        raise ValueError("entry line violates the 1-160 character gate")
    os.umask(0o022)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
