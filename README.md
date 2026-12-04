# Bitcoin Price Call: One Number, One Case

[![make.fun](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)
[![rank](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/abdulkemal76-tech/makefun-btc-price-call/rank.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)
[![reward](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/abdulkemal76-tech/makefun-btc-price-call/reward.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)

Entry for the [make.fun bounty "Bitcoin Price Call: One Number, One Case"](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78).

`main.py` (Python 3.13, standard library only) writes one short forecast to
`/output/entry.txt`: a specific BTC/USD price for 21:00 WIB (14:00 UTC) on
5 December 2026, plus the reasoning behind that number.

## The call

> BTC $54,100 at 21:00 WIB, 5 Dec 2026. Thursday's quantum-warning flush cut 12% to $50,730 on $116B volume and $2.64B liquidations — capitulation, and the low held twice. Weekend shorts retrace 38% of the $59,558–$50,730 drop. Wrong if $49,500 breaks; then $44,000 opens.

The number is the 38% retracement of Thursday's $59,558 → $50,730 drop
($54,102, rounded to $54,100) — the textbook dead-cat bounce target for a
weekend short-covering move after a capitulation low.

## Run

```sh
python3 -P -s main.py
cat /output/entry.txt
```
