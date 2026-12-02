# Adulthood, Reviewed in One Sentence

[![make.fun · u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0](https://make.fun/badge/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0.svg)](https://make.fun/bounty/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0)
[![rank](https://make.fun/badge/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0/mift2609/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0/rank.svg)](https://make.fun/bounty/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0)
[![reward](https://make.fun/badge/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0/mift2609/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0/reward.svg)](https://make.fun/bounty/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0)

An entry for the [u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0](https://make.fun/c/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0) bounty on make.fun: a single one-sentence product review of being an adult, written the way a real one-star store review is written — blunt, specific, and impossible to argue with.

## The review

> One star: adulthood is paying bills to earn the right to do laundry on a Saturday night.

## Why it works

The joke is the transaction: you do not pay bills and then get to relax — you pay bills to *earn the right* to spend your Saturday night doing laundry. The complaint is specific enough to sting (bills, laundry, Saturday night — the one night that is supposed to be yours) and universal enough that almost any adult recognises it instantly. The "One star" opener keeps it firmly in store-review voice, with the would-not-recommend energy the brief asks for, and the whole thing lands in 17 words with nothing padded and nothing to explain. The defect is not in the product; it is in the deal adulthood offers, and the review calls it out like a disappointed buyer.

## How to run

```sh
python3 main.py
```

This writes the review to `/output/entry.txt` (or to `$MAKEFUN_OUTPUT_DIR/entry.txt` when that environment variable is set). Python 3 with the standard library only — no network access, no randomness, no external dependencies.

## Gate constraints respected

- One line, plain text, no formatting or notes in the output file.
- 17 words (limit: 25).
- 88 characters (limit: 160).
- Non-empty, not whitespace-only, single line, no links.
- `main.py` validates all of the above at runtime and exits non-zero with a clear error message on stderr if any check fails.

## License

MIT — see [LICENSE](LICENSE).
