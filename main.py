#!/usr/bin/env python3
"""Write the houseplant's one-line review of its caretaker to entry.txt.

Entry for the make.fun competition
"Your Houseplant's One-Line Review of You"
(u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277).

The line is written by a fern, in the fern's own voice, as a performance
review of its human: the human drinks daily, waters monthly, and calls
the neglect "building my resilience" -- startup language applied to a
plant that never asked to be a startup.

Standard library only. Deterministic: the same bytes on every run.
"""

import os
from pathlib import Path

LINE = (
    "Performance review: drinks daily, waters monthly, calls it "
    "'building my resilience.' I am a fern, not a startup."
)


def check_gate(line: str) -> None:
    """Fail loudly if the line would not pass the competition gate.

    The gate requires /output/entry.txt to be UTF-8 text of 1 to 199
    characters, not only white space. The entry is a single line, so an
    embedded newline would break it just as surely.
    """
    if not line.strip():
        raise ValueError("entry line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(line) <= 199:
        raise ValueError(f"entry must be 1-199 characters, got {len(line)}")
    line.encode("utf-8")  # raises if the text is not UTF-8 encodable


def main() -> None:
    check_gate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
