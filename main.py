#!/usr/bin/env python3
"""Write the one-line excuse entry for the make.fun bounty."""

import os
import sys
from pathlib import Path

ENTRY = (
    "Sorry — I dictated my reply to my car's GPS instead of my phone; "
    "it's been recalculating 'yes, see you at 7' for 6 days and still "
    "insists dinner is 400 feet ahead."
)


def main() -> int:
    if not 1 <= len(ENTRY) <= 200 or not ENTRY.strip():
        print(f"entry length {len(ENTRY)} is outside 1-200 characters", file=sys.stderr)
        return 1
    if "\n" in ENTRY or ENTRY != ENTRY.strip():
        print("entry must be a single line without edge whitespace", file=sys.stderr)
        return 1

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")

    written = entry_path.read_text(encoding="utf-8")
    if written != ENTRY or not 1 <= len(written) <= 200:
        print("read-back verification failed", file=sys.stderr)
        return 1

    print(f"wrote {len(written)} characters to {entry_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
