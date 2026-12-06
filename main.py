#!/usr/bin/env python3
"""One Line, One Excuse — make.fun entry.

Writes a single funny sentence excusing why a game studio delayed its
biggest game again to /output/entry.txt (or $OUTPUT_DIR/entry.txt for
local runs). No trailing newline, UTF-8, 1-200 characters, one line.
"""

import os
import sys

ENTRY = (
    "We've delayed the game again because the loading screen escaped "
    "the build and moved into our office, where it has been stuck at "
    "97% for three weeks."
)


def main() -> int:
    if not 1 <= len(ENTRY) <= 200:
        print(f"entry is {len(ENTRY)} characters, must be 1-200", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if not ENTRY.strip():
        print("entry must not be only whitespace", file=sys.stderr)
        return 1

    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
