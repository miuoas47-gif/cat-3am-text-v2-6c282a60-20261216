#!/usr/bin/env python3
"""The Funniest One-Line Text From Your Cat at 3 A.M.

Writes exactly one line (max 120 characters) to entry.txt inside the
output directory named by MAKEFUN_OUTPUT_DIR, defaulting to /output.
Deterministic: same bytes on every run, no arguments, exits 0.
"""

import os
from pathlib import Path

LINE = (
    "u up? chased the red dot into the wall at 3am. "
    "the wall is pressing charges. I need a lawyer and snacks."
)


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE, "must be one line"
    assert LINE == LINE.strip() and "  " not in LINE, "no stray spacing"
    assert LINE.isascii(), "plain ASCII keeps the byte count honest"
    assert 0 < len(LINE) <= 120, f"line is {len(LINE)} chars, cap is 120"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
