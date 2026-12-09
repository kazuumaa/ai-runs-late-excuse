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
    assert line, "excuse must not be empty"
    assert "\n" not in line, "excuse must be a single line"
    assert 1 <= len(line) <= 140, f"excuse is {len(line)} chars, gate is 1-140"
    written_to = None
    for target in ("/output/entry.txt", "output/entry.txt"):
        try:
            directory = os.path.dirname(target)
            if directory:
                os.makedirs(directory, exist_ok=True)
            with open(target, "w", encoding="utf-8") as handle:
                handle.write(line)
            written_to = target
            break
        except OSError:
            continue
    assert written_to, "could not write entry.txt anywhere"
    # Round-trip verification: read the file back and confirm it holds
    # exactly the excuse we intended to submit, byte for byte.
    with open(written_to, encoding="utf-8") as handle:
        written = handle.read()
    assert written == line, "entry.txt does not match the excuse"
    print(f"wrote {len(written)} chars to {written_to} (verified)")


if __name__ == "__main__":
    main()
