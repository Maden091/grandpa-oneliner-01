#!/usr/bin/env python3
"""Grandpa's Funniest One-Liner — make.fun entry.

Prints the one-liner and writes the exact same line to entry.txt
inside $MAKEFUN_OUTPUT_DIR when that environment variable is set,
so the judge reading the output file sees the same text as stdout.
"""

import os
from pathlib import Path

LINE = (
    "At my age, getting lucky means finding my glasses "
    "before sitting on them."
)


def write_entry_file() -> None:
    """Write the line where the judge looks for it.

    Prefer $MAKEFUN_OUTPUT_DIR; fall back to /output when the
    variable is unset. A failed file write must never take the
    printed line down with it, so errors here stay silent.
    """
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        target = Path(output_dir)
        target.mkdir(parents=True, exist_ok=True)
        (target / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        pass


def main() -> int:
    print(LINE, flush=True)
    write_entry_file()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
