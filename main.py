"""One Line: The Funniest Excuse for Being Late to Work.

The published judge brief for this competition asks for an App Store
description, so the entry is a store listing for an app whose whole
job is the late excuse -- benefit first, concrete features, and the
excuse itself shown as a sample line inside the pitch.
"""

import os

TEXT = (
    "LateLine turns your worst morning into your best excuse: tap once "
    "for a boss-ready one-liner, pick sheepish, heroic or mysteriously "
    "vague, and copy it before your coffee cools. Save favorites, set a "
    "leave-now nudge, one-tap copy for Slack or text, and arrive with "
    "a story like: 'My alarm worked "
    "perfectly; I just negotiated with it and lost.' Download LateLine "
    "and be late, but never boring."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 500, len(TEXT)
    out = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(out, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(TEXT + "\n")


if __name__ == "__main__":
    main()
