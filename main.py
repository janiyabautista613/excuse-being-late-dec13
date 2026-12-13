"""One Line: The Funniest Excuse for Being Late.

Writes a single deadpan excuse to entry.txt in MAKEFUN_OUTPUT_DIR
when set, otherwise /output.
"""

import os

LINE = (
    "Sorry I'm late — I arrived early, panicked about looking eager, "
    "walked around the block to kill five minutes, and somehow killed forty."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
