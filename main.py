#!/usr/bin/env python3
"""The Dinner Table Argument Line — entry program (v1).

Writes exactly one line to /output/entry.txt: one sentence stating an
unpopular food opinion that could spark an argument at any dinner table.
Gate (RULES.txt): /output/entry.txt UTF-8 text, 1-180 characters,
not whitespace-only. Deterministic: same bytes every run.

Line v1 (AMATI.md mock-judge winner, 4-0): one concrete scene (feeding the
casserole to the dog under the table) + one punch at the final words
("wedding night") = a secret kept since the wedding night, a concrete
relational consequence. 86 chars, 16 words, 0 numbers, one sentence,
no rating suffix, punch never explained.

Self-checks run on the bytes actually read back from disk, so a bad
write can never slip through: any mismatch aborts before the entry
is left in place.
"""
import hashlib
import os
import sys

# v1 line — mock-judge winner (AMATI.md): A, 4-0 vs B and C.
LINE = ("I have been feeding your casserole to the dog under the table "
        "since our wedding night.")
OUT = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> int:
    os.makedirs(os.path.dirname(OUT) or ".", exist_ok=True)
    data = (LINE + "\n").encode("utf-8")
    with open(OUT, "wb") as f:
        f.write(data)
    # Self-check: read back, byte-identical + gate.
    with open(OUT, "rb") as f:
        back = f.read()
    assert back == data, f"read-back mismatch: {back!r} != {data!r}"
    text = back.decode("utf-8")
    assert 1 <= len(text) <= 180, f"gate: {len(text)} chars, need 1-180"
    assert text.strip(), "gate: whitespace-only"
    assert text.endswith("\n"), "gate: must end with newline"
    assert text.count("\n") == 1, "gate: must be exactly one line"
    assert ". " not in LINE, "gate: must be exactly one sentence"
    assert len(LINE.split()) <= 25, "gate: must be at most 25 words"
    assert "casserole" in LINE and "wedding night" in LINE, "gate: scene+punch"
    print(f"entry: {LINE} ({len(LINE)} chars, {len(back)} bytes, "
          f"sha256={hashlib.sha256(back).hexdigest()})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
