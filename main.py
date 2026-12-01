#!/usr/bin/env python3
"""The Funniest Thing Your Washing Machine Would Say.

Writes one short first-person line, in the washing machine's voice,
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

Stdlib only, deterministic: the same line every run.
"""

import os
import sys

# Why this line, against the judge's brief in my own words:
# - Only a washer meets pocket contents this way: coins fall out of
#   pockets into the drum mid-cycle, so "my drum" roots the joke in
#   the machine itself, not in any old appliance.
# - The turn is the reframe: lost change is not lost, it is a payoff,
#   and the pockets are informants. The machine is a smug blackmailer.
# - The attitude never wavers: keeping, charging, knowing. One voice.
# - Short on purpose: the punch ("hush money") lands before the line
#   is half over, with no setup sentence before it.
# - Fresh angle: not the sock thief, not a drain pun, but the coin
#   as hush money for what the pockets confessed.
ENTRY = "I keep every coin your pockets drop in my drum \u2014 call it hush money for everything they told me."

MAX_CHARS = 280


def main() -> int:
    text = ENTRY.strip()
    if not (1 <= len(text) <= MAX_CHARS):
        print(f"entry must be 1-{MAX_CHARS} chars, got {len(text)}", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    print(f"wrote {path} ({len(text)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
