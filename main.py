#!/usr/bin/env python3
"""How to Make Madam Moiselle Perfume — make.fun entry.

Writes one short DIY perfume recipe (an original "inspired by" recreation
from the public notes, NOT the proprietary commercial formula) to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output/entry.txt``).

Gate: the text must be UTF-8, 1-280 characters, not only whitespace.
This text is 276 characters (pure ASCII), measured by the script below
before writing; the program asserts the gate before writing.

Recipe (276 chars):
    Madam Moiselle-inspired DIY. Drops/10ml alcohol: T orange 4 mandarin 3
    bergamot 2 orange blossom 3;H Turkish rose 3 jasmine 2 ylang ylang 2
    mimosa 1;B patchouli 2 white musk 2 vanilla 2 vetiver 1 tonka 1
    opoponax 1. Macerate 3wk dark, shake, filter; patch-test 24h, no sun 12h

Proportions (drops per 10 ml perfumer's alcohol, 29 drops total):
    top   (12): orange 4, mandarin 3, bergamot 2, orange blossom 3
    heart (8):  Turkish rose 3, jasmine 2, ylang ylang 2, mimosa 1
    base  (9):  patchouli 2, white musk 2, vanilla 2, vetiver 1, tonka 1,
                opoponax 1
All 14 public notes are named; nothing is claimed to be the original formula.
Maceration: 3 weeks in the dark, shake, then filter.
Safety: patch-test 24 h; bergamot is phototoxic, so no sun for 12 h after
skin use. No IFRA limit figures or regulation numbers are stated anywhere:
none were verified, so none are invented.
"""

import os
import sys

ENTRY = (
    "Madam Moiselle-inspired DIY. "
    "Drops/10ml alcohol: "
    "T orange 4 mandarin 3 bergamot 2 orange blossom 3;"
    "H Turkish rose 3 jasmine 2 ylang ylang 2 mimosa 1;"
    "B patchouli 2 white musk 2 vanilla 2 vetiver 1 tonka 1 opoponax 1. "
    "Macerate 3wk dark, shake, filter; patch-test 24h, no sun 12h"
)

# Gate check, enforced before any write: 1-280 characters, not blank.
assert ENTRY == ENTRY.strip(), "entry must not start/end with whitespace"
assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars, gate is 1-280"
assert ENTRY.isascii(), "entry must be plain ASCII so chars == bytes"


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Read-back verification: the file on disk must be byte-identical to
    # the gated text (guards against partial writes / encoding drift).
    with open(path, "rb") as f:
        on_disk = f.read()
    assert on_disk == ENTRY.encode("utf-8"), "read-back mismatch"
    print(f"wrote {len(ENTRY)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
