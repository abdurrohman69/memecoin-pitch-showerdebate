#!/usr/bin/env python3
"""One-Line Memecoin Pitch -- make.fun bounty entry.

Writes a single invented memecoin pitch (one line, 1-160 chars) to
/output/entry.txt. No network, no dependencies, Python stdlib only.

The pitch: LaundryChairCoin ($CHAIR) -- the coin for the clothes stranded
on the chair, too clean to wash and too dirty to hang. The name and the
line need each other: "appreciate" is both what those limbo clothes
finally get and what a coin is supposed to do, so the pitch only works
attached to that name. Champion-upgrade pick: beat the previous
ShowerDebateCoin pitch 2-0 in blind order-swapped pairwise duels, then
beat two other finalists and winner archetypes the same way.
"""

import os
import sys

# The entry text, exactly as it will be judged (no trailing newline).
COIN_NAME = "LaundryChairCoin"
TICKER = "CHAIR"
PITCH = "for clothes too clean to wash and too dirty to hang — at last, they can appreciate"

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
MAX_CHARS = 160


def build_pitch() -> str:
    """Assemble the one-line pitch from its parts."""
    return f"{COIN_NAME} (${TICKER}): {PITCH}."


def validate_pitch(text: str) -> None:
    """Enforce the competition gate before writing anything."""
    if not text or not text.strip():
        raise ValueError("pitch must not be empty or whitespace-only")
    if len(text) > MAX_CHARS:
        raise ValueError(f"pitch is {len(text)} chars, over the {MAX_CHARS} limit")
    if "\n" in text or "\r" in text:
        raise ValueError("pitch must be a single line")


def selftest() -> int:
    """Check the pitch without writing the output file.

    Prints the pitch, its character count and the gate verdict, and
    exits non-zero if any gate rule fails. Useful for local runs where
    /output is shared with other builders.
    """
    text = build_pitch()
    try:
        validate_pitch(text)
    except ValueError as exc:
        print(f"SELFTEST FAIL: {exc}")
        return 1
    words = text.split()
    print(f"pitch : {text}")
    print(f"chars : {len(text)} (limit {MAX_CHARS})")
    print(f"words : {len(words)}")
    print(f"lines : 1")
    print("SELFTEST OK: gate passes")
    return 0


def main() -> int:
    if "--selftest" in sys.argv[1:]:
        return selftest()
    text = build_pitch()
    validate_pitch(text)
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"Wrote {len(text)} chars to {OUTPUT_PATH}")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
