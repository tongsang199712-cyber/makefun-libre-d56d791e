# Kitchen Perfumery: An Inspired-by Libre Recipe

[![make.fun](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e)
[![rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/tongsang199712-cyber/makefun-libre-d56d791e/rank.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/leaderboard)
[![reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/tongsang199712-cyber/makefun-libre-d56d791e/reward.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e)

A small deterministic Python program that writes one short, original DIY perfume recipe inspired by Libre's public notes — the entry for make.fun's "Kitchen Perfumery: An Inspired-by Libre Recipe" bounty. Every ingredient is in grams for one 30ml bottle, with top, heart and base notes, simple mixing and maceration steps, and one patch-test safety note. It is an original inspired-by blend, not the proprietary formula.

## Entry text

> Kitchen Perfumery: an original Libre-inspired blend (not the proprietary formula) for one 30ml bottle, 26.2g total. Weigh everything on a 0.1g kitchen scale.
> Top: mandarin 0.5g, blackcurrant 0.3g, petitgrain 0.4g.
> Heart: lavender 1.0g (bridges top to heart), orange blossom 0.7g, jasmine 0.4g.
> Base: vanilla 0.5g, cedar 0.3g, musk 0.4g, ambergris accord 0.2g.
> Carrier: perfumer's alcohol 21.5g.
> Steps: 1) Weigh base, heart, then top oils into a clean glass bottle; stir 1 minute. 2) Add alcohol, cap, shake 30 seconds. 3) Macerate 14 days in a dark cupboard, shaking daily; rest 2 days, then decant into a spray bottle.
> Safety: patch-test the diluted spray on your inner elbow and wait 24 hours; never apply undiluted oils to skin, and stop if it stings.

## Run it

```sh
python3 main.py
```

Writes `/output/entry.txt` (UTF-8, 754 characters). Deterministic: the same recipe every run.
