#!/usr/bin/env python3
"""ETH Tomorrow: The Sharpest Price Call Wins.

Entry for the make.fun bounty
https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4

The program's output is exactly one sentence: an exact ETH/USD price
call for tomorrow (Thursday, Dec 10, 2026), the single catalyst behind
it, and the exact level that proves the call wrong. Per the bounty's
sealed rules the sentence is at most 160 characters, and the program
writes it to /output/entry.txt -- the file the judge compares -- as
well as printing it to stdout.

The call was written on Wed Dec 9, 2026, from that day's market data
(as of about 16:40 UTC / 23:40 WIB): ETH was trading around
$1,515-1,532, up about 7% on the day, on a day range of $1,402.65
low to $1,541.74 high (open $1,414.20), rebounding from the $1,327
low hit on Sat Dec 6 during the quantum-scare selloff (NSA/CISA
joint advisory Dec 1-3). ETH has reclaimed the $1,500 resistance it
lost in the crash and is up about 16% from its December low. The call puts the Thu Dec 10 close at $1,560, just above today's
high of $1,541.74 -- the rebound continuing, not yet testing the 7-day
high of $1,669. Wrong if ETH closes back below $1,500.

Standard library only. No network access, no randomness -- output is
deterministic.
"""

import os

CALL = (
    "ETH closes Thursday, Dec 10, at $1,560, extending its rebound from "
    "the $1,327 low as the quantum-scare selloff reverses; a close below "
    "$1,500 proves it wrong."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(CALL)
    print(CALL)


if __name__ == "__main__":
    main()
