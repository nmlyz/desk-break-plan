#!/usr/bin/env python3
"""Write a seven-day desk-break plan to /output/entry.txt.

The plan is fixed text: one short routine per day, five minutes or less,
no equipment. Every run writes byte-identical output.
"""

import os
import stat

ENTRY = (
    "Seven-Day Desk-Break Plan: 5 min a day, no equipment. Sit tall, feet flat. "
    "Gentle, pain-free moves only; stop if it hurts.\n"
    "Day 1, 10:30 \u2014 Neck: chin tucks 5x5s; ear-to-shoulder 15s each side; "
    "shoulder rolls 10 back; look out the window 20s.\n"
    "Day 2, 11:00 \u2014 Shoulders: shrug up 3s, drop, 8x; arm circles 10 each way; "
    "desk push-away, arms straight, 20s.\n"
    "Day 3, 13:30 \u2014 Back: seated twist, hold chair arm, 20s each side; "
    "chair cat-cow 6 rounds; stand, hands on hips, gentle bend 10s.\n"
    "Day 4, 15:00 \u2014 Eyes & breath: look 20 ft away 20s, 3x; box breathing 4s in, "
    "4s hold, 4s out, 4x; unclench jaw.\n"
    "Day 5, 10:30 \u2014 Hips & legs: seated march 10 each leg; ankle circles 10 each way; "
    "calf raises 10; blade squeeze 5x5s.\n"
    "Day 6, 14:00 \u2014 Wrists & fingers: prayer stretch 15s; wrist circles 10 each way; "
    "finger spreads 5x5s; shake hands 10s.\n"
    "Day 7, 16:30 \u2014 Full reset: chin tucks 5x5s; shoulder rolls 10; seated twist "
    "20s each side; far gaze 20s; breath 4s in, 6s out, 4x."
)


def main():
    if not 1 <= len(ENTRY) <= 1000:
        raise ValueError("entry must be 1 to 1000 characters, got %d" % len(ENTRY))
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = ENTRY.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)
    print("wrote %s (%d characters)" % (path, len(ENTRY)))


if __name__ == "__main__":
    main()
