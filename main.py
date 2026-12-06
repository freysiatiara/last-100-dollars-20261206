"""What You'd Do With Your Last $100 — make.fun entry.

Writes one line (at most 280 characters) to /output/entry.txt:
exactly what the entrant would spend their last $100 on, and why.
"""

import os

ENTRY = (
    "I'd spend my last $100 on a tank of gas and drive to my "
    "grandmother's house one more time, because the last $100 "
    "should buy the last goodbye I actually get to say."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
