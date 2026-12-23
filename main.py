#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Elevator Gave for Stopping
Between Floors.

Writes the elevator's excuse (one line, at most 160 characters, no
quotation marks) to /output/entry.txt. Deterministic, standard
library only, independent of the caller's working directory.
"""

from pathlib import Path

# Final line: the grudge is concrete (both arrows, every morning),
# the machine voice stays deadpan, and the punchline lands on the
# last word -- the one direction the passenger never asked for.
LINE = (
    "I stopped between 3 and 4 because the guy on 4 presses both my "
    "arrows every morning, so today I chose the only direction he "
    "had not earned: neither."
)


def main() -> None:
    assert "\n" not in LINE, "entry must be one line"
    assert '"' not in LINE, "entry must carry no quotation marks"
    assert 1 <= len(LINE) <= 160, f"entry is {len(LINE)} chars, gate is 1-160"
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        fallback = Path(__file__).resolve().parent / "output" / "entry.txt"
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(LINE + "\n", encoding="utf-8")
    print(f"the elevator's excuse: {len(LINE)} chars")


if __name__ == "__main__":
    main()
