#!/usr/bin/env python3
"""Letter to Your Future Self: One Crypto Lesson -- make.fun free bounty.

The entry is a short LETTER to the writer's own future self about ONE
crypto lesson: one concrete moment, what it cost, and one rule to hold on to.
It must read as a real letter (salutation, direct address, sign-off), not as
an essay or a list of advice.

WIN METHOD -- three ORIGINAL candidate letters drafted in-session, sharpest
wins:

  A (rejected -- sold the rent money): "Dear future me, in October 2023 I
  sold 40 SOL at $41 to cover one month's rent, then watched SOL hit $210 by
  March 2024 -- $6,760 I sold for $1,640. Keep a core you never sell for a
  bill."  Specific and painful, but 'sold too early' is the single most
  common crypto-regret letter a judge will read, and the lesson (don't sell
  your whole stack) is generic advice dressed as a moment.

  B (rejected -- the tip): "Dear future me, in November 2024 a friend
  tipped me a dog coin at $0.00042 and I put in $500 without reading a
  single line about it; it fell 92% in six days. A tip is not research."
  Concrete numbers, but the memecoin-tip story is the second most common
  trope in the pile, and the payoff is a slogan, not something to hold on to.

  C (CHOSEN -- tomorrow is where the money went): 1.05 BTC left on FTX
  because moving it felt like a chore for tomorrow; FTX froze withdrawals
  the morning of 11 November 2022; eighteen months later eleven cents on
  the dollar came back -- $1,900 of $17,300.  Most specific (a named
  exchange, a dated morning, an exact balance, an exact recovery), freshest
  angle (the loss is not a bad trade but a postponed chore -- procrastination
  as the villain), most surprising twist (the lesson is a same-day rule, and
  the closing line turns 'tomorrow' itself into the place the money went),
  tightest wording, and the only candidate whose lesson is a rule the future
  self can actually keep: the day you buy it is the day you move it.

The program is deterministic and stdlib-only. It writes the letter to
entry.txt inside $MAKEFUN_OUTPUT_DIR and verifies it on the way out:
pinned word/character counts, the letter addresses the future self, the one
moment and the one lesson are present, and a read-back round-trip that
matches byte for byte.
"""

import os
import sys

LETTER = (
    "Dear future me,\n"
    "\n"
    "On 11 November 2022 I had 1.05 BTC sitting on FTX and a hardware wallet\n"
    "still in its box, because moving it felt like a chore I would do\n"
    "tomorrow. FTX froze withdrawals that morning, and eighteen months later\n"
    "I got back eleven cents on the dollar \u2014 $1,900 of the $17,300 it was\n"
    "worth.\n"
    "\n"
    "So here is the rule, and it is not negotiable: the day you buy it is\n"
    "the day you move it. No \u2018tomorrow\u2019. Tomorrow is where the money went.\n"
    "\n"
    "\u2014 Me"
)

# Pinned shape of the submitted letter (counted by this program, see gates).
EXPECTED_WORDS = 89  # pinned after the first two runs (89 words, 447 chars)
EXPECTED_CHARS = 447

# The letter's required beats: salutation, moment, lesson.
REQUIRED_BEATS = (
    "Dear future me,",      # it is a letter to the future self
    "11 November 2022",     # the one concrete moment, dated
    "1.05 BTC",             # the exact stake
    "FTX froze withdrawals",  # what happened that morning
    "the day you buy it is the day you move it",  # the one lesson, kept
)


def check(letter):
    """Run every gate; return a list of failures (empty means pass)."""
    failures = []
    words = letter.split()
    if EXPECTED_WORDS and len(words) != EXPECTED_WORDS:
        failures.append("word count %d, expected %d" % (len(words), EXPECTED_WORDS))
    if EXPECTED_CHARS and len(letter) != EXPECTED_CHARS:
        failures.append("char count %d, expected %d" % (len(letter), EXPECTED_CHARS))
    # Beats are matched on the letter with line breaks folded to spaces, so
    # a phrase wrapped across two lines still counts as present.
    folded = " ".join(letter.split())
    for beat in REQUIRED_BEATS:
        if beat not in folded:
            failures.append("required beat missing: %r" % beat)
    if not letter.startswith("Dear future me,"):
        failures.append("letter does not open by addressing the future self")
    if "\u2014 Me" not in letter:
        failures.append("letter has no sign-off")
    return failures


def main():
    failures = check(LETTER)
    if failures:
        for failure in failures:
            print("GATE FAIL: %s" % failure, file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(LETTER + "\n")

    # Read-back round-trip: what landed on disk must be the letter, byte exact.
    with open(out_path, "r", encoding="utf-8") as handle:
        on_disk = handle.read()
    if on_disk != LETTER + "\n":
        print("GATE FAIL: read-back mismatch", file=sys.stderr)
        return 1

    print(LETTER)
    print("---")
    print("words: %d  chars: %d  beats: %d/%d"
          % (len(LETTER.split()), len(LETTER), len(REQUIRED_BEATS),
             len(REQUIRED_BEATS)))
    print("wrote %s" % out_path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
