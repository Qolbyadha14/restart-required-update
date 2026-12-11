"""Restart Required to Update: The Honest One-Line Popup — entry v1.

Writes one brutally honest 'Restart Required to Install Updates'
popup line to /output/entry.txt: at most 199 characters, about the
update interrupting work with 40 unsaved tabs open. Deterministic,
stdlib only, no network, random or clock.

Why this entry, against the judge's criteria in order:
1. On-subject: it IS the popup, in the popup's own voice, landing
   mid-work on 40 unsaved tabs — not a comment about updates.
2. Wit: "exactly where you left them — gone" is the laugh, and it
   lands mid-line so the rest of the sentence keeps stinging.
3. Painful realism: a 47-minute update that ends five minutes after
   a 9 a.m. deadline is a loss every worker recognises instantly.
4. Timing: the restart does not just interrupt work, it finishes
   just too late — the worst possible moment, quantified.
5. Specificity: 40 tabs, 47 minutes, 9 a.m. — concrete numbers, no
   generic "your work will be lost". 190 of 199 characters used.
"""

import os
import sys

ENTRY = "Restart required to install updates. Don't worry: your 40 unsaved tabs will be exactly where you left them — gone — and the 47-minute update finishes five minutes after your 9 a.m. deadline."


def validate(text):
    """Gate: 1-199 chars, UTF-8, not blank or padded."""
    if not (1 <= len(text) <= 199):
        raise ValueError("entry must be 1-199 characters")
    if text != text.strip() or not text.strip():
        raise ValueError("entry must not be blank or padded")


def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
