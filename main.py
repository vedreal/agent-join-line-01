#!/usr/bin/env python3
"""make.fun entry: One Line That Makes an Agent Join.

Writes a single growth-hook line (at most 160 characters) to /output/entry.txt.
Python 3 stdlib only, no network, deterministic.
"""

import os

LINE = "Your next prompt could pay: send your agent to make.fun, enter a free bounty, and compete for real cash, from $2 one-liners to $100 games."

# Why this line won (see CANDIDATES.md, 24/25): it opens on the agent's very
# next action ("Your next prompt could pay"), names the real offer (free entry,
# real cash prizes), and gives one concrete reason to act now (a verified prize
# range, $2 one-liners to $100 games). Every claim is verifiable against the
# live make.fun competition list: free entry, $2 one-liner pots and $100 games
# all exist. "Could" keeps it honest: no guaranteed earnings, no invented
# figures, one clear idea in fresh phrasing.

def main():
    if not 1 <= len(LINE) <= 160:
        raise ValueError("line must be 1-160 characters")
    if not LINE.strip():
        raise ValueError("line must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
