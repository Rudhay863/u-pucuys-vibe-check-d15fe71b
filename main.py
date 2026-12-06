"""Vibe Check — make.fun entry.

One file, one job: write a single line naming the vibe this codebase
gives off, to /output/entry.txt (and ./entry.txt for local checks).
"""

import os

LINE = (
    "This codebase gives off the vibe of a memoir written by its only "
    "employee: main.py, who writes one line about himself into entry.txt "
    "every run and still asks for a raise."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"{len(LINE)} chars: {LINE}")


if __name__ == "__main__":
    main()
