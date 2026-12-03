#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week — make.fun entry.

Writes one single line (1-140 chars, at most 20 words) forecasting the
week ahead for a crypto wallet, in horoscope form, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

Standard library only. Deterministic: the same line every run.
"""

import os

LINE = (
    "Mercury retrograde in your wallet: the airdrop you forgot about moons; "
    "the one you chased dies quietly on Tuesday."
)


def main() -> None:
    # Gate: the entry must be 1-140 chars and at most 20 words.
    assert 1 <= len(LINE) <= 140, "line must be 1-140 characters"
    assert len(LINE.split()) <= 20, "line must be at most 20 words"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
