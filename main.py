#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out.

Writes the entry line to <output_dir>/entry.txt.

Output directory: $MAKEFUN_OUTPUT_DIR, or /output by default.
Gate (per RULES.txt): entry.txt must be UTF-8 text of 1 to 140 characters,
not only whitespace. The program self-checks the gate before writing and
exits 1 on violation.

Python 3.13 standard library only.
"""

import os
import sys

ENTRY = (
    "Bitcoin: 0.8% issuance undercuts gold's ~1.6% mine growth "
    "while ETF demand soaks up the float \u2014 flows can reverse, "
    "but scarcity wins."
)

MAX_CHARS = 140
OUTPUT_FILENAME = "entry.txt"


def main() -> int:
    # Gate: non-empty, non-whitespace-only, 1..140 characters, UTF-8.
    if not ENTRY or not ENTRY.strip():
        print("gate failed: entry is empty or whitespace only", file=sys.stderr)
        return 1
    if len(ENTRY) > MAX_CHARS:
        print(
            f"gate failed: entry is {len(ENTRY)} characters, "
            f"over the {MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1
    try:
        data = ENTRY.encode("utf-8")
    except UnicodeEncodeError as exc:
        print(f"gate failed: entry is not UTF-8: {exc}", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("gate failed: entry must be a single line", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, mode=0o755, exist_ok=True)
        path = os.path.join(out_dir, OUTPUT_FILENAME)
        tmp_path = path + ".tmp"
        with open(tmp_path, "wb") as fh:
            fh.write(data)
            fh.flush()
            os.fsync(fh.fileno())
        os.replace(tmp_path, path)
        os.chmod(path, 0o644)
    except OSError as exc:
        print(f"write failed: {exc}", file=sys.stderr)
        return 1
    # Read-back check: confirm what landed on disk still passes the gate.
    try:
        with open(path, "rb") as fh:
            written = fh.read()
    except OSError as exc:
        print(f"verify failed: cannot re-read {path}: {exc}", file=sys.stderr)
        return 1
    if written != data:
        print("verify failed: written bytes differ from entry", file=sys.stderr)
        return 1
    print(f"wrote {path} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
