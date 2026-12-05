#!/usr/bin/env python3
"""Entry program for the "Sell a Comb to a Bald Man in One Line" bounty.

Writes one sales line (113 characters, inside the 1-199 gate) to
/output/entry.txt. Standard library only, no network, no clock,
no randomness: two runs write byte-identical output.
"""
import os
import sys
from pathlib import Path

TEXT = (
    "For the man who has everything except hair: this comb "
    "polishes what matters \u2014 your confidence, daily, in seconds."
)


def main() -> int:
    if not (1 <= len(TEXT) <= 199):
        print(f"entry text is {len(TEXT)} characters, outside the 1-199 gate",
              file=sys.stderr)
        return 1
    if not TEXT.strip():
        print("entry text is only whitespace", file=sys.stderr)
        return 1
    # One line, and the line must actually sell the comb.
    if "\n" in TEXT or "comb" not in TEXT.lower():
        print("entry must be one line selling the comb", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / "entry.txt"
    data = TEXT.encode("utf-8")
    out.write_bytes(data)
    written = out.read_bytes()
    if written != data:
        print("output differs from entry text after write", file=sys.stderr)
        return 1
    print(f"wrote {out} ({len(written)} bytes, {len(TEXT)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
