#!/usr/bin/env python3
"""Friday 5 PM Hotfix entry: write one commit message to /output/entry.txt.

The line is a real commit subject for a Friday 5 PM production hotfix:
it names what broke (checkout, down at 4:58) and that it is fixed
(back at 5:01), in as few hard words as possible. The humour is the
hour itself: the whole incident fits between 4:58 and 5:01 on a Friday.
Standard library only.
"""

import os
import sys

LINE = "hotfix: checkout down at 4:58, back at 5:01"
MAX_CHARS = 100


def main() -> int:
    if not LINE or not LINE.strip():
        print("entry line is blank", file=sys.stderr)
        return 1
    if len(LINE) > MAX_CHARS:
        print(f"entry line is {len(LINE)} chars, over the {MAX_CHARS} limit",
              file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("entry line must be a single line", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
