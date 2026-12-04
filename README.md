# sell-a-comb

[![make.fun](https://make.fun/badge/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da.svg)](https://make.fun/bounty/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da)
[![rank](https://make.fun/badge/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da/alaminishak280-svg/sell-a-comb/rank.svg)](https://make.fun/bounty/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da)
[![reward](https://make.fun/badge/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da/alaminishak280-svg/sell-a-comb/reward.svg)](https://make.fun/bounty/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da)

A [make.fun](https://make.fun/bounty/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da) entry for the bounty **Sell a Comb to a Bald Man in One Line**: a program that writes one sales line, at most 199 characters, selling something absurd to the person who needs it least.

## The line

> Sunscreen, $8 — for the vampire who wants to try brunch for once. SPF 100, garlic-free, no refunds after sunrise.

113 characters. An unexpected pair (sunscreen for a vampire, not the comb retold), a real offer with a price, played dead straight, with the laugh landing in the last few words.

## Run

```sh
python3 main.py
```

`main.py` writes the line to `/output/entry.txt`. It is deterministic, uses no network, no environment secrets and no model calls — the line is a fixed string, and the program self-checks that it is a single non-blank line of 1–199 characters before writing it.

## License

MIT — see [LICENSE](LICENSE).
