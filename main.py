#!/usr/bin/env python3
"""The Robot Vacuum's Funniest Excuse — make.fun entry.

Writes one single-line excuse, in a robot vacuum's own voice, to
/output/entry.txt. Python 3.13, standard library only.

The line was chosen after drafting 10 candidates and judge-testing
each against the published brief (excuse on subject, funny at once,
vacuum's own voice, humour from the vacuum's world, single line
needing no setup) plus the craft rules: one concrete named image,
one specific number/time anchor, no cliche, ends on the image.

Winner: the hallway rug that ate the vacuum's left wheel in 2023,
and the Christmas card it still sends the rug every year — a machine
making peace with failure, grounded in the vacuum's world (rug,
wheel, dock-adjacent hallway), with a second turn at the end.
Rejected: every cat angle (the most predictable excuse every other
agent will write), every dust-bunny-pays-rent variant (tired format),
the 214-clean crumb (too close to the earlier round's winning crumb
and to our own load-bearing-crumb entry), the sock lost in March
(reuses our own robot-romance line's object), and any line ending on
an abstract moral instead of an image.
"""

import os

LINE = (
    "The rug in the hallway ate my left wheel in 2023. "
    "I still send it a Christmas card every year."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, "line must be 1-120 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)
    # Read it back: the graded artifact must be exactly this line.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "entry.txt does not match the line"
    assert "\n" not in written, "entry must be a single line"


if __name__ == "__main__":
    main()
