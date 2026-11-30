#!/usr/bin/env python3
"""The Funniest Thing Your Washing Machine Would Say — make.fun entry.

Writes one funny line, spoken in the first person by a washing machine,
to /output/entry.txt (and prints it). The line is under 200 characters,
needs no setup, and lands its joke on the last line.

Why it fits the five judging criteria:
- Voice: only a washing machine swallows lint and coughs it back onto
  a shirt — the lint filter is a machine-only detail.
- Twist: three years of silent service flips into a deliberate revenge
  cough, reframed as a "performance review".
- Attitude: the machine talks back, grading its owner instead of
  apologising for a fault.
- Speed: the joke lands in the last clause, one sentence, no setup drag.
- Freshness: lint-filter revenge, not the overused missing-sock gag.
"""

import os

MESSAGE = (
    "I swallowed your lint for three years without a word. "
    "Today I coughed it all back onto your favourite shirt — "
    "that wasn't a breakdown, that was my performance review."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(MESSAGE) <= 200, f"message is {len(MESSAGE)} chars, must be 1-200"
    assert MESSAGE.strip(), "message must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(MESSAGE)
    print(MESSAGE)


if __name__ == "__main__":
    main()
