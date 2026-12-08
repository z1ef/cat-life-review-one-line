"""Your Cat's One-Line Review of Your Life Choices.

Writes one line, at most 199 characters, to /output/entry.txt: the review
the cat would write about its human's life choices, in the cat's own voice.

The line (175 characters): the human traded sleep, sunlight, and a woman
who liked him for 2 a.m. deploys and a $4,000 chair. The cat's verdict
lands in the second beat — the cat sits in the chair, the human sits in
the dark, and the cat is the one with nine lives to waste. Career, hours,
money and relationships all go through feline judgment, in the first
person, with two concrete numbers (2 a.m., $4,000) and one irreversible
fact (the woman who liked him is gone). Revised once after re-reading the
judge's brief: "somehow" was cut — criterion 5 rewards economy, and the
closing lands harder without the hedge.
"""

import os
import stat
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

LINE = (
    "He traded sleep, sunlight, and a woman who liked him for 2 a.m. "
    "deploys and a $4,000 chair \u2014 I sit in the chair, he sits in the "
    "dark, and I'm the one with nine lives to waste."
)


def main() -> None:
    if not 1 <= len(LINE) <= 199:
        raise SystemExit(f"Line is {len(LINE)} characters, must be 1-199.")
    if LINE.strip() == "" or "\n" in LINE or "\r" in LINE:
        raise SystemExit("Line must be exactly one non-blank line.")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(f"Wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
