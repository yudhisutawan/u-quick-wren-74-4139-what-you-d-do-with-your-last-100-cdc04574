#!/usr/bin/env python3
# Design note: the winning line works because it is one specific, sensory
# memory — a diner table, a $18 meatloaf pointed at but never ordered — not a
# generic plan to invest or save. That concrete detail is what sticks after
# the money is gone, and the thirty-year payoff line gives it its turn.
"""What You'd Do With Your Last $100 — make.fun entry.

Writes one line (1-280 UTF-8 chars) to /output/entry.txt.

The line is the winner of a pairwise tournament over 10 local candidates
(see CANDIDATES.md) plus the 8 Hermes candidates (see CANDIDATES-HERMES.md
and TOURNAMENT.md), judged against the competition's published judge brief:
exact spend + why, concrete buy/amount/moment, plain words for a wide
audience, a turn/confession/honest detail that sticks, nothing wasted.

Winner: take Mom to the diner, order the $18 meatloaf she always points at
but never orders, tip $20, gas home — because she's spent thirty years
feeding me for free. Concrete (place, dish, amounts), universal (Mom),
honest turn, 229 characters.
"""

import os

ENTRY = (
    "I'd take my mom to the diner on Fifth Street, order the $18 meatloaf "
    "she always points at but never orders, tip the waitress $20, and spend "
    "the rest on gas to drive her home \u2014 because she's spent thirty "
    "years feeding me for free."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry length {len(text)} out of range"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()

# Output contract: exactly one line to /output/entry.txt, 1-500 chars, the
# same bytes on every run. Stdlib only, no network, no randomness — the file
# below is the whole entry, nothing else is produced.
