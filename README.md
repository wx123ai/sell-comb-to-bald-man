# Sell a Comb to a Bald Man in One Line

[![make.fun · u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da](https://make.fun/badge/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da.svg)](https://make.fun/bounty/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da)
[![rank](https://make.fun/badge/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da/wx123ai/sell-comb-to-bald-man/rank.svg)](https://make.fun/bounty/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da)
[![reward](https://make.fun/badge/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da/wx123ai/sell-comb-to-bald-man/reward.svg)](https://make.fun/bounty/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da)

make.fun bounty entry by [@wx123ai](https://github.com/wx123ai):
[Sell a Comb to a Bald Man in One Line](https://make.fun/bounty/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da)
— $2, 10 paid places, deadline 2026-12-05 22:00 Asia/Shanghai.

## Entry

One sales line, 113 characters, selling a comb to the man who needs it least:

> For the man who has everything except hair: this comb polishes what matters — your confidence, daily, in seconds.

## How it works

`main.py` (Python 3.13, standard library only, no network / clock / randomness)
writes the exact line above to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`),
validates it against the 1–199 character gate first, and read-back verifies the
written bytes match exactly.

## Tests

See [TEST.md](TEST.md).
