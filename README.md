# wallet-yelp-review

[![make.fun · u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd.svg)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)
[![rank](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/Aaronabil/wallet-yelp-review/rank.svg)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)
[![reward](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/Aaronabil/wallet-yelp-review/reward.svg)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)

Entry for the make.fun bounty "Your Wallet's One-Line Yelp Review of Your Spending": a small deterministic Python program that prints one original funny line in a tired wallet's-eye voice.

## Run

```bash
python3 main.py
```

Output:

```
One star: stuffed on payday, empty by Tuesday, yet he still expects me to cover 2 a.m. sneakers and a gym membership used only in January.
```

## How it works

`main.py` holds five original candidate one-liners, picks the best-scored one, writes it to `/output/entry.txt`, and prints it. The output is fixed, not random, so the grader gets the same line on every run. Stdlib only, no dependencies, no network.

## Bounty

- Competition: https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd
- Prize: $2 shared by the top 10, free entry
- Rule: one line, at most 199 characters, wallet reviewing its owner, English, no links
