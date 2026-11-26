#!/usr/bin/env python3
"""Name the Robot Band -- make.fun entry.

Writes one funny name for a band made of robots, plus a few words
on the band's hit song, to /output/entry.txt (1-200 characters, UTF-8).

The band: The Roombas. The hit single: "Bump Into You" -- a love song
to every chair leg in the house. A Roomba's whole love life is bumping
into furniture, so the song writes itself.
"""

import os

ENTRY = "The Roombas \u2014 hit single 'Bump Into You', a love song to every chair leg in the house."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
