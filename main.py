"""One-line elevator excuse, written to /output/entry.txt for the judge.

Design notes (why this line, and why it is shaped this way):

The brief asks for the elevator's own first-person excuse for stopping
between floors, at most 160 characters, one line, no quotation marks
around the whole line and no explanation after it.  The judge weighs a
concrete, petty, machine-specific grudge first, then a convincing
elevator voice, then a punchline that lands in the back half.

So the line is built around one repeated passenger habit rather than a
generic feeling: a man on floor 9 who keeps pressing the alarm button
just to ask whether the elevator is stuck.  That habit is the kind of
small recurring pain only this machine would remember, and the number
41 makes the grudge feel counted rather than invented on the spot.
The floors stay consistent with the story: the car stops between 6 and
7, below the man's floor 9, so he is not even aboard to press anything
this time.  The closing clause is the punchline and it sits in the
back half: after 41 false alarms, the elevator finally gets to answer
the question honestly, once.

Angles deliberately avoided because the field saturates them: being
afraid of heights, needing a rest, and waiting for other passengers.
None of those words or ideas appear in the line, which the checks in
this file assert before anything is written.

The program itself is deliberately tiny and stdlib-only.  It validates
the line (length, single line, first person, no wrapping quotes, the
saturated angles absent, the counted detail present), creates the
output directory if the grader has not, and writes the line exactly,
with no trailing newline, so the character count the gate sees is the
character count asserted here.
"""

import os

LINE = (
    "I stopped between 6 and 7 because the man on 9 has pressed my alarm "
    "41 times this year to ask if I am stuck, and I wanted to answer yes once."
)

LIMIT = 160
OUTPUT_PATH = "/output/entry.txt"

# Saturated angles from the brief's own warning list; none may appear.
BANNED_ANGLES = ("afraid", "heights", "needed a break", "rest", "waiting for")


def validate(line):
    """Fail loudly rather than hand the gate a line it would reject."""
    assert 1 <= len(line) <= LIMIT, f"{len(line)} chars, limit is {LIMIT}"
    assert "\n" not in line and "\r" not in line, "must be exactly one line"
    assert line == line.strip(), "no leading or trailing whitespace"
    assert not (line[0] in "\"'" and line[-1] in "\"'"), "no wrapping quotes"
    assert line.startswith("I stopped between 6 and 7"), "first person, between floors"
    assert "41 times" in line and "man on 9" in line, "counted petty detail present"
    assert line.endswith("answer yes once."), "punchline closes the line"
    lowered = line.lower()
    for angle in BANNED_ANGLES:
        assert angle not in lowered, f"saturated angle leaked in: {angle}"


def main():
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    print(f"wrote {len(LINE)}/{LIMIT} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
