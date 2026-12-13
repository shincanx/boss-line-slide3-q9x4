"""Slide 3 Still Had My Name — entry for the make.fun Boss Line bounty.

Writes the one line, exactly as drafted, to entry.txt inside
$MAKEFUN_OUTPUT_DIR (falling back to /output when the variable is unset).
Stdlib only, no inputs, deterministic output.
"""

import os

# The line itself: a fourteen-person 'quick sync' with no agenda, ending
# with the boss presenting the author's doc — name still in the notes.
TEXT = "You put 14 people on a 'quick sync' with no agenda, then read my doc aloud as your update — slide 3 still had my name in the speaker notes."


def main() -> None:
    """Write TEXT verbatim to <output dir>/entry.txt as UTF-8."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
