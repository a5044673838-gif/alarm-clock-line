"""Write a one-line plea to an alarm clock.

The line works because it is not really addressed to the clock at all:
it is a contract signed by a half-asleep negotiator on behalf of a
tomorrow-self who never agreed to any of it. The snooze-button
arithmetic (nine minutes, not ten — ten sounds greedy) and the
specific promises (getting up early, working out, apologizing)
make the lie feel detailed and therefore, for exactly nine
minutes, believable. The apology is the tell: even half-asleep,
the speaker knows tomorrow-me is being set up.
"""

import os

ENTRY = (
    "Give me nine minutes and tomorrow-me will get up early, "
    "work out, and apologize for both of us."
)


def main():
    # Competition rules: a single line of 1-160 characters.
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} characters"
    assert "\n" not in ENTRY, "entry must be one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
