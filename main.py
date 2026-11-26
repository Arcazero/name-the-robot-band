#!/usr/bin/env python3
"""Name the Robot Band -- make.fun entry.

Writes one funny name for a band made of robots, plus a few words
on the band's hit song, to /output/entry.txt (1-200 characters, UTF-8).
"""

import os

# The joke, in pieces: a robot vacuum band needs a name that is both
# the appliance (Roomba) and a band pun (the Roombas), and its hit
# single has to be about what a Roomba actually does all day -- bump
# into furniture. "Bump Into You" turns that bumping into a love song
# to the chair legs it keeps hitting.
BAND = "The Roombas"
SONG = "'Bump Into You'"
TAGLINE = "a love song to every chair leg in the house."

ENTRY = f"{BAND} \u2014 hit single {SONG}, {TAGLINE}"

# Guard: the entry must be a short, valid UTF-8 line. Fail loudly
# rather than writing something out of spec.
assert 1 <= len(ENTRY) <= 200, f"entry length {len(ENTRY)} outside 1-200 chars"
ENTRY.encode("utf-8")


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
