#!/usr/bin/env python3
"""Write the one-line excuse to /output/entry.txt."""

import os

TEXT = (
    "12% was my two weeks' notice. You opened the camera anyway, "
    "so today's my last day — effective now."
)


def main() -> None:
    line = " ".join(TEXT.split())
    assert 1 <= len(line) <= 140, len(line)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
