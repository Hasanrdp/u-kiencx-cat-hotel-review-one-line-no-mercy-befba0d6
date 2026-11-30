#!/usr/bin/env python3
"""Cat Hotel Review: One Line, No Mercy -- make.fun entry.

The program writes one line to /output/entry.txt: a cat's one-line hotel
review of its human, with the human as the hotel -- concierge, reservation
desk and staff in a single guest complaint. Deterministic: the same bytes
on every run, no network, no randomness, standard library only.

The output is checked against a pinned byte count and SHA-256 before the
program prints anything, so a changed line fails loudly instead of
silently submitting something else.
"""

import hashlib
import os
import sys

REVIEW = "The in-room safe holds my treats. I know the code. The code is 'sit.' I refuse."

EXPECTED_BYTES = 79
EXPECTED_SHA256 = "f3250b63468ba34403782323ec86821a741d810bd73607545444116374428a80"


def main():
    text = REVIEW
    if not (1 <= len(text) <= 159):
        print(f"entry is {len(text)} characters, gate needs 1-159",
              file=sys.stderr)
        return 1
    if text.strip() == "":
        print("entry is only whitespace", file=sys.stderr)
        return 1
    data = text.encode("utf-8")
    if len(data) != EXPECTED_BYTES:
        print(f"entry is {len(data)} bytes, expected {EXPECTED_BYTES}",
              file=sys.stderr)
        return 1
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        print(f"entry sha256 {digest}, expected {EXPECTED_SHA256}",
              file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(data)
    print(f"wrote {len(data)} bytes to /output/entry.txt")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
