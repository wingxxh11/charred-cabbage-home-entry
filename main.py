"""Taste of Home: One Line, One Trick.

Writes one home recipe line to /output/entry.txt: a named dish and the
one trick that makes it taste like home.
"""

import os

LINE = (
    "Auntie's cabbage wedges taste like home: sear cut-side down in "
    "pork fat for 4 minutes until the edges blacken, splash in vinegar "
    "so it sizzles, and take the smoke alarm as applause."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
