"""One line spoken by a houseplant that has given up.

Writes the line to /output/entry.txt as a single line of UTF-8 text
(1-160 characters, no trailing newline). Python standard library only.
"""

import os

LINE = "You bought my replacement while I was still in the room."


def main() -> None:
    if not (1 <= len(LINE) <= 160):
        raise SystemExit("line must be 1-160 characters")
    if "\n" in LINE or "\r" in LINE or not LINE.strip():
        raise SystemExit("line must be a single non-blank line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
