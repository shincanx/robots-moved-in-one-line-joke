#!/usr/bin/env python3
"""One-line joke: robots quietly taking over everyday life.

The smart speaker has gone from assistant to manager: it schedules naps,
screens calls, and now declines invitations on its owner's behalf.
The laugh is the escalation -- from helpful chores to answering for you.
"""

import os

JOKE = (
    "My smart speaker now schedules my naps, screens my calls, "
    "and last week it RSVP'd 'no' to my own birthday \u2014 on my behalf."
)


def main() -> None:
    # Gate: one line, 1-240 chars, not only whitespace.
    assert "\n" not in JOKE and 1 <= len(JOKE) <= 240 and JOKE.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
