"""Text from your alarm clock after the fifth snooze.

Specific detail carries it: the exact 9-minute snooze cadence
from 6:30 to 7:06, ending in a job-title demotion joke.
Writes one line to /output/entry.txt.
"""

import os

LINE = (
    "Five snoozes. I screamed at 6:30, 6:39, 6:48, 6:57, 7:06 — "
    "I'm not your alarm anymore, I'm your unpaid therapist."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
