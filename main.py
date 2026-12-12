#!/usr/bin/env python3
"""Funniest Loading Screen Tip for Real Life — entry program.

Strategy report (Protokol Top 5 — rubric analysis first)
--------------------------------------------------------
Rubric (judge weighs, most important first):
  1. A single sentence of at most 25 words that works as a loading
     screen tip about surviving everyday adult life.
  2. The laugh comes from a small, familiar adult chore or indignity,
     not a generic joke about being tired or busy.
  3. One clean turn, landing on a first read with no explaining.
  4. Loading screen voice: second person, short, fake helpfulness.
  5. Quotable enough to send to a friend.
Gate: /output/entry.txt is UTF-8 text of 1-160 characters.

Leaderboard study: this competition runs blind rounds (board hidden,
metrics withheld, 4,417 submissions already), so ranks 1-10 cannot be
read live; that was verified through the public API. Patterns taken
from the rubric and past one-liner shape instead: name one concrete
chore, keep the helpful instruction straight-faced, and put the turn
in the final words.

Angle chosen: the brief itself names laundry, the refilling inbox,
and rent day, so the field will be crowded with those three. Trash
juice is the opposite — a tiny, specific, instantly recognised adult
indignity nobody puts in a loading screen. The fake-helpful warning
("check for leaks") turns into game language ("boss fight") and the
punchline lands on the last word: your socks, where every adult has
already lost this fight once.

Program: writes the tip to /output/entry.txt (no trailing newline,
so the gate counts exactly the tip's characters) and prints it to
stdout. It asserts the tip is one sentence of at most 25 words and
1-160 characters before writing. Deterministic: the tip is a
constant, no input, no network, no randomness, standard library only.
"""

import os

TIP = (
    "Tip: Check the trash bag for leaks before lifting it; "
    "trash juice starts the boss fight in your socks."
)

# Verified by running the entry: 19 words, 102 characters — inside
# both the 25-word brief limit and the 1-160 character gate.
WORD_LIMIT = 25
CHAR_LIMIT = 160


def main() -> None:
    assert 1 <= len(TIP) <= CHAR_LIMIT, f"tip must be 1-160 chars, got {len(TIP)}"
    assert len(TIP.split()) <= WORD_LIMIT, f"tip must be <=25 words, got {len(TIP.split())}"
    assert "\n" not in TIP, "tip must be a single sentence on one line"
    # The grader mounts its output dir at /output and also exports it
    # as MAKEFUN_OUTPUT_DIR; prefer the variable when it is set so the
    # file lands in the scored artifact dir in either layout.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TIP)
    print(TIP)


if __name__ == "__main__":
    main()
