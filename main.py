#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase — make.fun entry generator.

Writes the single roast line to $OUTPUT_DIR/entry.txt with no trailing
newline. Python 3 standard library only.

Output gate (all checks must pass before anything is written):
  * 1-180 characters;
  * exactly one line — no newline or carriage return;
  * not blank, and no leading or trailing whitespace;
  * no control characters (U+0000-U+001F and DEL U+007F);
  * valid UTF-8 (enforced by the explicit UTF-8 write and the
    read-back round-trip check below, which re-reads entry.txt and
    compares it byte-for-byte against the line).

The output is deterministic: the same fixed line is written every run.
"""

import os
import sys

LINE = "Somewhere in this repo a 400-line function called doStuff handles auth, billing, and the developer's unresolved guilt."


def main() -> int:
    if not (1 <= len(LINE) <= 180):
        print(f"error: line is {len(LINE)} characters, must be 1-180", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("error: line must be a single line", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("error: line must not be only whitespace", file=sys.stderr)
        return 1
    if LINE != LINE.strip():
        print("error: line must not have leading or trailing whitespace", file=sys.stderr)
        return 1
    if any(ord(c) < 32 or ord(c) == 127 for c in LINE):
        print("error: line must not contain control characters", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR")
    if not out_dir:
        out_dir = "/output" if os.path.isdir("/output") else "./output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    with open(path, "r", encoding="utf-8", newline="") as f:
        if f.read() != LINE:
            print("error: written entry does not match the line", file=sys.stderr)
            return 1
    print(f"wrote {path} ({len(LINE)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
