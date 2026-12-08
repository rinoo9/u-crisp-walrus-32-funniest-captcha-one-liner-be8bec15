"""Funniest CAPTCHA One-Liner entry.

Writes a single line, spoken by a CAPTCHA challenge to a human who keeps
failing the traffic-light test, to /output/entry.txt.
"""

import os

LINE = (
    "Congratulations: you have now failed the traffic-light test four times. "
    "Please select all images containing a human who can actually see "
    "traffic lights."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
