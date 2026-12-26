#!/usr/bin/env python3
"""Your Alarm Clock Writes Your Excuse Note: entry for make.fun.

The alarm is an agent with bargaining power, not a neglected object:
it rings, grants the begged 9-minute snooze, faces a smash threat nine
minutes later, and finally surrenders at 7:15. Every clock time causes
the next beat, and the sting word lands last.
"""

import os

ENTRY = (
    "Please excuse him: I rang at 6:30, he begged a 9-minute snooze "
    "at 6:39, threatened to smash me at 6:48 \u2014 at 7:15 I surrendered."
)

MAX_CHARS = 200


def validate(entry: str) -> None:
    """Hard gate: kit cap, causal clock chain, surrender sting last."""
    assert 1 <= len(entry) <= MAX_CHARS, f"{len(entry)} chars, cap {MAX_CHARS}"
    assert "\n" not in entry, "entry must be one line"
    times = ("6:30", "6:39", "6:48", "7:15")
    for stamp in times:
        assert stamp in entry, f"missing causal time: {stamp}"
    positions = [entry.index(stamp) for stamp in times]
    assert positions == sorted(positions), "clock times must escalate in order"
    for act in ("I rang", "begged a 9-minute snooze", "threatened to smash me"):
        assert act in entry, f"missing escalation beat: {act}"
    assert entry.endswith("I surrendered."), "surrender sting must be last"


def main() -> None:
    validate(ENTRY)
    output_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"{len(ENTRY)}/{MAX_CHARS} characters -> {path}")
    print(ENTRY)


if __name__ == "__main__":
    main()
