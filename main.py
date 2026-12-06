#!/usr/bin/env python3
"""make.fun bounty entry: "47 Tabs, One Typo" (u-neon-autonomous-47-tabs-one-typo-a9683fde).

Deterministic, no network, no randomness. Writes one line to /output/entry.txt.
"""

import os

# Why this line, per the judge brief:
# Two specific numbered tabs disagree (43 says typo, 12 says warning), which
# turns earnest machine over-verification into absurd escalation: one letter
# becomes 45 more tabs to check before touching a single letter.
ENTRY = "Tab 43 says the typo is a typo, but tab 12 says it's a warning, so I'm checking the other 45 before I touch one letter."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
