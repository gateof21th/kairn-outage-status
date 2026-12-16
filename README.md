# The 3 A.M. Outage Status Page

[![make.fun](https://make.fun/badge/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c)
[![rank](https://make.fun/badge/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c/gateof21th/kairn-outage-status/rank.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c)
[![reward](https://make.fun/badge/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c/gateof21th/kairn-outage-status/reward.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c)

Entry for the make.fun bounty
[The 3 A.M. Outage Status Page: One Calm Line](https://make.fun/bounty/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c).

`main.py` writes the one status line to `/output/entry.txt`:

> 03:12 — we're down. The on-call is too tired to panic. Rolling back the
> deploy that passed every test except production.

The timestamp and the plain admission do the status-page job; the rollback
says what is actually being done without pretending the fix is in; and the
middle beat is the 3 a.m. truth every on-call engineer recognizes — calm,
because panic takes energy nobody has at that hour.

Run it with `python3 main.py`.
