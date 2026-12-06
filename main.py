#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December — v2 entry.

Writes one exact Bitcoin price call plus one sentence of concrete reasoning
to /output/entry.txt. Deterministic: no network, no randomness, fixed text.
"""
import os

ENTRY = (
    "Bitcoin closes at $43,912 on 7 December: the bounce off the $41,034 "
    "intraday low fades under the $44,867 24-hour high after a 25% seven-day "
    "slide exhausts sellers without restoring momentum."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
