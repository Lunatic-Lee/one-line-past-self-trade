#!/usr/bin/env python3
"""Write the one-line entry for the make.fun bounty
"One Line to Your Past Self Before That Trade".

The entry is a single warning to your past self before that trade.
"""

ENTRY = "It's 2:14 a.m. You're about to put $4,000 into a coin whose whitepaper you read for 11 seconds. Close the tab \u2014 the only rocket tonight is your account, falling."

MAX_LENGTH = 280
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if len(ENTRY) > MAX_LENGTH:
        raise SystemExit(
            f"ENTRY is {len(ENTRY)} characters, over the {MAX_LENGTH} limit."
        )

    if "\n" in ENTRY or "\r" in ENTRY:
        raise SystemExit("ENTRY must be a single line (no newline characters).")

    import os

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

    print(f"Wrote {len(ENTRY)}-character entry to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
