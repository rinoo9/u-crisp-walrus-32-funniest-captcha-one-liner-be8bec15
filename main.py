"""Funniest CAPTCHA One-Liner — round 2.

Writes one line a CAPTCHA says to a human proving they are not a robot.
Pure standard library, deterministic, no network, no file reads.
"""

import os

LINE = (
    "You passed. Unfortunately, so did 14,000 robots this morning "
    "\u2014 so please prove you're human by failing this one on purpose."
)


def validate(line):
    if not line or not line.strip():
        raise ValueError("entry must not be blank")
    if len(line) > 200:
        raise ValueError("entry must be at most 200 characters")
    return line


def main():
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
