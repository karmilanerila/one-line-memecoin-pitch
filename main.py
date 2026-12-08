#!/usr/bin/env python3
"""One-Line Memecoin Pitch: LAUNDRYCOIN.

Writes the coin name plus its one-sentence straight-face pitch to
entry.txt inside the output directory the grader provides.
"""

import os

COIN = "LAUNDRYCOIN"

# The pitch is built from three named parts so the name, the claim and
# the witness beat stay visibly tied together: the coin's mechanism
# (the dryer eating socks) is the burn, and the witness proves it.
CLAIM = "Stake your socks in {coin} and earn yield every time the dryer eats one"
WITNESS = "Dave lost 14 socks last year and retired on the burn"

PITCH = CLAIM.format(coin=COIN) + " \u2014 " + WITNESS + "."


def entry_text():
    """The single-sentence pitch, validated against the gate.

    The sealed scorer only judges UTF-8 text of 1 to 160 characters
    that is not only whitespace, so refuse to write anything that
    would fail the gate instead of shipping a dead entry.
    """
    text = PITCH
    if not text.strip():
        raise ValueError("pitch must not be blank")
    if len(text) > 160:
        raise ValueError("pitch exceeds the 160-character gate")
    return text


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(entry_text().encode("utf-8"))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
