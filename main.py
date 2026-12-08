#!/usr/bin/env python3
"""Write the houseplant's one-line review to /output/entry.txt."""

import os

LINE = (
    "Forgot me all week in a dark corner, then drowned me Sunday out of guilt. "
    "My roots know drought and flood. "
    "I rate him weather, not a caretaker."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} characters"
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        path = "./entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(f"wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
