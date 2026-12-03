#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week.

Writes one line -- next week's horoscope for a crypto wallet -- to
``entry.txt`` inside the output directory.

Standard library only. No network, no input files, no randomness:
the same line comes out on every run.

The output directory comes from ``MAKEFUN_OUTPUT_DIR`` and defaults
to ``/output`` (the harness's output directory). The line is checked
against the competition's gate before it is written: one line,
at most 20 words, 1 to 140 characters, not only white space.
"""

import os
from pathlib import Path

LINE = (
    "Next week your wallet finds its luck in the couch cushions: "
    "one airdrop, three dust tokens, and rent due Monday."
)


def check(line: str) -> None:
    """Fail loudly instead of writing an entry the gate would refuse."""
    if not line.strip():
        raise ValueError("horoscope line is blank")
    if "\n" in line or "\r" in line:
        raise ValueError("horoscope line must be a single line")
    if len(line.split()) > 20:
        raise ValueError("horoscope line is over 20 words")
    if not 1 <= len(line) <= 140:
        raise ValueError("horoscope line is outside 1-140 characters")


def main() -> None:
    check(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
