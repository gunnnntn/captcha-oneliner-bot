#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner — make.fun entry.

Writes one line to /output/entry.txt.

Judge criteria, in order (RULES.txt):
  1. It IS one line a CAPTCHA challenge says to a human trying to prove
     they are not a robot — anything else loses to any funny CAPTCHA line.
  2. The joke lands on the first read: a real twist or sting, not a riddle.
  3. The voice is the machine's own: polite, suspicious, faintly smug.
  4. Tight within 200 characters, no warm-up, no second line, no padding.
  5. Fresh angle, not a robot joke everyone has already read.

Gate: /output/entry.txt must be UTF-8 text of 1-200 characters, not only
whitespace.

Chosen line (see strategy-used.md for the 9 candidates and the reasons):
the CAPTCHA catches the human sighing at the screen — one concrete scene,
one punchline, and the sting lands on the reader: "You just did."

Python standard library only. No network, no files read, no starter-kit
code copied: the line below is written fresh for this bounty.
"""

import os

ENTRY = (
    "You may proceed once you prove you're not a robot. "
    "Hint: robots never sigh at this screen. You just did."
)


def main() -> None:
    # Gate self-check: refuse to write an entry that would fail the
    # scorer (1-200 characters, not only whitespace).
    if not 1 <= len(ENTRY) <= 200 or not ENTRY.strip():
        raise SystemExit("entry violates the 1-200 character gate")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    path = os.path.join(output_dir, "entry.txt")
    os.makedirs(output_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
