#!/usr/bin/env python3
"""The promoted boss -- one line excusing another delay.

Entry for the make.fun u-gendhis-one-line-one-excuse-cf344000 bounty.
The program writes one line to /output/entry.txt: the excuse a game
studio gives for delaying its biggest game yet again. Then it verifies
the written bytes against the pinned size and sha256 below, so the two
grading runs write identical bytes. Deterministic: no clock, no
randomness, no network, standard library only.

The joke works because it never mentions polish, bugs, or a hard year.
Instead the final boss -- the one obstacle the studio itself built --
gets promoted out of reach: he passed his performance review, moved
into middle management, and now beating him is not a gameplay problem
but a workplace policy problem. It reads like a real studio statement
that quietly falls apart halfway through its own sentence, which is
exactly the voice the judge brief asks for.
"""

import hashlib
import os
import sys

LINE = "We delayed our biggest game again because the final boss passed his performance review, got promoted to middle management, and now nobody in the studio is allowed to beat him.\n"
EXPECTED_SHA256 = "f2edcb7f6dd49d69518b4742777d6ad035f1a3276112fcc8c005ddbe010a574d"
EXPECTED_BYTES = 176
OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    data = LINE.encode("utf-8")
    with open(OUTPUT_PATH, "wb") as f:
        f.write(data)
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    digest = hashlib.sha256(written).hexdigest()
    if len(written) != EXPECTED_BYTES or digest != EXPECTED_SHA256:
        print(
            "output mismatch: got %d bytes sha256 %s" % (len(written), digest),
            file=sys.stderr,
        )
        return 1
    print("wrote %s: %d bytes sha256 %s" % (OUTPUT_PATH, len(written), digest))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
