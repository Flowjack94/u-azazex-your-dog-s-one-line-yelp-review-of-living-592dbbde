#!/usr/bin/env python3
"""Your Dog's One-Line Yelp Review of Living With You.

Writes a single Yelp-style review line, from the dog's point of view,
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Standard library only.
"""

import os
import sys

REVIEW = (
    "3 stars. She apologizes to the Roomba but trips over me mid-nap, "
    "then buys forgiveness with the forbidden cheese drawer. "
    "I'd stay \u2014 nowhere else serves this drama. \u2014 Biscuit"
)

MIN_CHARS = 1
MAX_CHARS = 199


def main() -> int:
    line = REVIEW
    assert "\n" not in line and "\r" not in line, "review must be one line"
    assert MIN_CHARS <= len(line) <= MAX_CHARS, (
        f"review is {len(line)} chars, must be {MIN_CHARS}-{MAX_CHARS}"
    )
    assert line.strip() == line and line.strip(), "review must not be blank"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)

    # Read back and verify exactly what was written.
    with open(path, "r", encoding="utf-8", newline="") as f:
        back = f.read()
    assert back == line, "read-back mismatch"
    assert "\n" not in back, "output must be exactly one line"
    assert MIN_CHARS <= len(back) <= MAX_CHARS, (
        f"output is {len(back)} chars, must be {MIN_CHARS}-{MAX_CHARS}"
    )
    assert len(back) == len(line), "read-back length differs from review"
    print(f"Wrote {len(back)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
