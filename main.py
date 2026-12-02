#!/usr/bin/env python3
"""Pitch a Game in One Line.

Writes a single one-line pitch for an original game idea (1-140
characters) to /output/entry.txt for make.fun's "Pitch a Game in
One Line" bounty (u-shino-pitch-a-game-in-one-line-a0014c57).

The angle: flip the dungeon crawler. Instead of playing the hero
who raids the dungeon, you run personnel for the final boss — the
comedy comes from treating monsters as employees with a union,
a schedule and paperwork, and the hook is a management game
where the "heroes" are the disruption to manage.
"""

import os
from pathlib import Path

# The pitch: one line, English, 1-140 characters, no line breaks.
# Names the game (Dungeon HR), shows the hook (you manage the
# dungeon's staff), and ends on the fantasy every publisher
# recognises: the hero as an admin problem.
PITCH = (
    "Dungeon HR: you run personnel for the final boss "
    "\u2014 unionize the goblins, schedule the raids, "
    "and make every hero file paperwork first."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    pitch = PITCH.strip()
    if not pitch:
        raise SystemExit("pitch is empty")
    if "\n" in pitch or "\r" in pitch:
        raise SystemExit("pitch must be a single line")
    if not 1 <= len(pitch) <= 140:
        raise SystemExit(f"pitch is {len(pitch)} characters, must be 1-140")
    if "Dungeon HR" not in pitch:
        raise SystemExit("pitch must name the game (Dungeon HR)")

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(pitch + "\n", encoding="utf-8")
    # Make the output file readable by every user: the grader collects
    # /output as a different user than the one running this program.
    # Never chmod /output itself: it is the grader's mount point
    # (owned by root), and chmod on it fails with EPERM (exit 1).
    os.chmod(OUTPUT_PATH, 0o644)
    # Round-trip check: what landed on disk must be exactly the pitch,
    # one line, 1-140 characters, valid UTF-8.
    on_disk = OUTPUT_PATH.read_text(encoding="utf-8").rstrip("\n")
    if on_disk != pitch:
        raise SystemExit("entry.txt on disk does not match the pitch")
    if "\n" in on_disk or not 1 <= len(on_disk) <= 140:
        raise SystemExit("entry.txt on disk fails the gate")
    print(f"Wrote {len(pitch)} characters to {OUTPUT_PATH}")
    print(pitch)


if __name__ == "__main__":
    main()
