"""Ruinwright pitch entry for The Hundred-Play Pitch Jam.

Writes one original four-line game pitch as plain text to
/output/entry.txt. The pitch must stay within the competition's caps:
1-800 characters and at most 120 words.
"""

import os
import sys

PITCH = (
    "Name: Ruinwright\n"
    "Hook: You build the dungeon, then you have to rob it \u2014 every "
    "trap you lay is one you will have to dodge yourself.\n"
    "Core loop: In the first 30 seconds you sketch three rooms and hide "
    "one treasure, one trap and one monster in each; then you play the "
    "thief who must steal it all back before the torches burn out.\n"
    "Why replay: Your dungeon keeps every room you ever drew, so run 100 "
    "is a maze built from 99 of your own choices, and the room where you "
    "died last time reappears haunted by your own ghost, who knows your "
    "favourite route and guards it.\n"
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 800
MAX_WORDS = 120


def main() -> int:
    if not PITCH.strip():
        print("error: pitch is empty", file=sys.stderr)
        return 1
    if len(PITCH) > MAX_CHARS:
        print(
            f"error: pitch is {len(PITCH)} characters, over the "
            f"{MAX_CHARS} cap",
            file=sys.stderr,
        )
        return 1
    if len(PITCH.split()) > MAX_WORDS:
        print(
            f"error: pitch is {len(PITCH.split())} words, over the "
            f"{MAX_WORDS} cap",
            file=sys.stderr,
        )
        return 1
    lines = PITCH.strip().splitlines()
    if len(lines) != 4:
        print(f"error: pitch has {len(lines)} lines, expected 4", file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(PITCH)
    # Verify the round-trip: what the grader reads must be exactly
    # what we wrote, valid UTF-8 within the caps.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if written != PITCH:
        print("error: written file does not match pitch", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
