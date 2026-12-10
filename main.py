#!/usr/bin/env python3
"""One-Sentence Dev Horror Story: write the entry to /output/entry.txt.

Stdlib only. No network, no randomness, no clock, no reading files
outside this repository. The story is embedded in this file.
"""

import os
import sys

STORY = (
    "On Friday evening I deployed straight to production, ran rm -rf in "
    "the wrong folder, and watched our only database \u2014 the one with "
    "no backup \u2014 delete itself forever."
)


def main() -> int:
    if not (1 <= len(STORY) <= 200):
        print(f"error: story is {len(STORY)} characters, must be 1-200",
              file=sys.stderr)
        return 1
    if not STORY.strip():
        print("error: story is only whitespace", file=sys.stderr)
        return 1
    if STORY.count(".") != 1 or not STORY.endswith("."):
        print("error: story must be exactly one sentence", file=sys.stderr)
        return 1
    if "\n" in STORY or "\r" in STORY:
        print("error: story must be a single line", file=sys.stderr)
        return 1
    if any(ord(ch) < 32 for ch in STORY):
        print("error: story contains control characters", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(STORY)

    with open(path, "r", encoding="utf-8") as f:
        back = f.read()
    if back != STORY:
        print("error: read-back mismatch", file=sys.stderr)
        return 1

    print(f"wrote {len(STORY)} characters to {path}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
