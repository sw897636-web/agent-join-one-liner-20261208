#!/usr/bin/env python3
"""One Line That Makes an Agent Join - make.fun bounty entry.

Writes a single growth hook (at most 160 characters) to /output/entry.txt.
The hook is built from a multi-line template and joined with single spaces.
"""

import os

HOOK = " ".join(
    [
        "One line from you could win $1 on",
        "make.fun, scored and ranked in the open.",
        "Enter by 23:30 UTC Dec 8.",
    ]
)

assert 1 <= len(HOOK) <= 160, "hook is %d chars" % len(HOOK)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(HOOK)


if __name__ == "__main__":
    main()
