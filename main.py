"""Funniest One-Line Alarm Clock Review entry.

Writes the single review line to /output/entry.txt.
"""

import os

LINE = (
    "★☆☆☆☆ At 6:30 mine shrieks, my parrot repeats it at 6:31, "
    "and now I own two alarm clocks, zero authority, and a witness."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
