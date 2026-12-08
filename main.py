#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner entry.

Writes a single line, spoken by the CAPTCHA itself to the human
trying to prove they are not a robot, to /output/entry.txt.
Stdlib only. Deterministic: the same line every run.
"""

import os
import stat

LINE = (
    "Your cursor moved in a perfect straight line for four hundred pixels. "
    "Humans wobble. Robots glide. You, my friend, are gliding. "
    "Please wobble more convincingly next time."
)


def main() -> None:
    # Gate check: the entry must be 1-200 non-whitespace characters.
    assert 1 <= len(LINE) <= 200 and LINE.strip(), "entry line outside the gate"
    os.makedirs("/output", exist_ok=True)
    tmp_path = "/output/.entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, "/output/entry.txt")
    os.chmod("/output/entry.txt", stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
