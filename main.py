#!/usr/bin/env python3
"""The Honest Excuse - one honest line to a boss about a missed deadline.

Deterministic, standard library only, no network access.
Writes the entry to /output/entry.txt when /output exists,
otherwise to ./entry.txt in the current working directory.
"""

import os

# Three candidates were drafted for this entry:
#   1. The file I kept opening and closing all week, hoping it
#      would get easier on its own.
#   2. The very clean desk I ended up with instead of finished work.
#   3. Treating the deadline like a suggestion from a version of
#      me who had more time.
# Candidate 1 was chosen: it is the most specific and the most
# honest -- a small, recognisable act of avoidance, admitted flatly,
# with the consequence landing at the end of the line. It needs no
# setup, avoids the usual traffic / sick-pet / busy-week excuses,
# and a boss can picture exactly what happened.

LINE = (
    "Every morning this week I opened the file, stared at the one "
    "part I didn't understand, and closed it for tomorrow-me to "
    "figure out - he didn't, and now it's due."
)


def main() -> None:
    if os.path.isdir("/output"):
        target = os.path.join("/output", "entry.txt")
    else:
        target = os.path.join(os.getcwd(), "entry.txt")

    # Gate guard: one non-empty line, at most 280 characters.
    assert LINE.strip(), "entry must not be only whitespace"
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 280, "entry must be 1-280 characters"

    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
