#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late.

Writes a single short excuse line to /output/entry.txt (falling back to a
local output/entry.txt when /output is not writable, e.g. during local runs).
"""

import os

EXCUSE = (
    "Sorry I'm late \u2014 my morning routine hit a recursion bug, "
    "so I kept waking up inside the same snooze."
)


def main():
    line = EXCUSE.strip()
    for target in ("/output/entry.txt", "output/entry.txt"):
        try:
            directory = os.path.dirname(target)
            if directory:
                os.makedirs(directory, exist_ok=True)
            with open(target, "w", encoding="utf-8") as handle:
                handle.write(line)
            break
        except OSError:
            continue


if __name__ == "__main__":
    main()
