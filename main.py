"""Restart Required to Update: The Honest One-Line Popup.

Writes the one-line popup text to /output/entry.txt, as the bounty
program contract requires, and also prints it to stdout.
"""

import os

LINE = (
    "Restart required: I picked the exact moment your 40 unsaved tabs "
    "finally made sense. Save nothing, trust me."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, "entry line must be 1-199 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
