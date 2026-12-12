"""Write one reply to a 4:45 PM quick-call ping to /output/entry.txt.

At most 25 words and within the 1-160 character gate: a fake-moustache
meeting joke with the cost landing at five. Pure Python 3.13 standard
library, deterministic, no network, no input read.
"""

import os

LINE = (
    "Sure, at 4:45 a 'quick call' is just a meeting in a fake "
    "moustache. Send it; I'll cancel having a life at five."
)


def main():
    # Exactly one line, no trailing newline: the gate counts characters.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
