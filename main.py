"""One Line: The Funniest Excuse for Calling in Sick (make.fun).

Angle: skip the crowded tropes (Roomba, unionized immune system, quitting
voice, cat manager) for a fresh, instantly visual paradox with a hard
number and a last-words reversal — bedridden, yet the watch logged 4,382
coughed-up steps, closed the activity rings, and congratulated the workout.
Picked from 24 candidates by pairwise scoring, then tightened with a
"Boss," excuse framing and the "coughed up" pun after an 18-candidate
challenge round (see dev/ during development).
"""

import os

ENTRY = (
    "Boss, I haven't left bed, but I've coughed up 4,382 steps, closed my "
    "rings, and my watch just congratulated me on the workout."
)

assert 1 <= len(ENTRY) <= 160, f"entry must be 1-160 chars, got {len(ENTRY)}"
assert "\n" not in ENTRY, "entry must be a single line"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
