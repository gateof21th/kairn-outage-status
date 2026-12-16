#!/usr/bin/env python3
"""The 3 A.M. Outage Status Page: one calm line.

Writes the status line to /output/entry.txt. The voice we want is the
official status page at 3 a.m.: a timestamp, a plain admission that
production is down, the concrete thing being done about it, and just
enough sleep-deprived honesty to make a tired reader smile instead of
refresh in a panic.
"""

import os

LINE = (
    "03:12 — we're down. The on-call is too tired to panic. "
    "Rolling back the deploy that passed every test except production."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
