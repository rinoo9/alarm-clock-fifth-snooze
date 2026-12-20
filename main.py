"""Alarm clock text after the fifth snooze, written to entry.txt."""

import os

LINE = (
    "Snooze five: last night you promised dawn yoga, "
    "Maya's already at the 9 a.m. meeting, "
    "and I'm sending her this screenshot."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
