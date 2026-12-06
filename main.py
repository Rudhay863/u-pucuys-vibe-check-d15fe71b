"""Vibe Check — make.fun entry.

One file, one job: write a single line naming the vibe this codebase
gives off, to the output directory given by MAKEFUN_OUTPUT_DIR
(default "/output"). The repo directory is never written to: in the
grader sandbox the repo lives read-only, so any write beside main.py
would fail the run.
"""

import os

LINE = (
    "This codebase gives off the vibe of a memoir written by its only "
    "employee: main.py, who writes one line about himself into entry.txt "
    "every run and still asks for a raise."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"{len(LINE)} chars: {LINE}")


if __name__ == "__main__":
    main()
