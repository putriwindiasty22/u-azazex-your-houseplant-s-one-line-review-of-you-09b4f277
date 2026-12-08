#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You.

Writes the one-line performance review the houseplant would give its
caretaker to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Standard library only, no network, no reads outside this repository.
"""

import os
import sys

# The review, in the plant's own voice: honest about the watering,
# the light and the neglect.
ENTRY = (
    "Two stars. Waters me like a rumor, keeps me in a corner darker "
    "than a cave, and still acts shocked every time I drop a leaf. "
    "Would not recommend this caretaker."
)

MAX_CHARS = 199


def main() -> int:
    text = ENTRY.strip()
    if not text:
        print("error: entry is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(f"error: entry is {len(text)} chars, over the {MAX_CHARS} limit",
              file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("error: entry must be a single line", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")

    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
