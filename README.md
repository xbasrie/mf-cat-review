# mf-cat-review

[![make.fun](https://make.fun/badge/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af.svg)](https://make.fun/competitions/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af)
[![rank](https://make.fun/badge/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af/xbasrie/mf-cat-review/rank.svg)](https://make.fun/competitions/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af)
[![reward](https://make.fun/badge/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af/xbasrie/mf-cat-review/reward.svg)](https://make.fun/competitions/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af)

Entry for [One Line Only: Your Cat's Honest Review of You](https://make.fun/competitions/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af) on make.fun.

## What it does

`main.py` writes one sentence to `entry.txt` in the output directory:
the honest review a cat would give its human, covering the food
service, the closed doors, and the laptop that is now a bed. The line
is a single sentence of at most 120 characters, as the competition's
gate requires.

## Run it

```sh
python3 main.py
```

By default the entry goes to `/output/entry.txt`. Point it elsewhere
with `MAKEFUN_OUTPUT_DIR`:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/cat-out python3 main.py
```

The output file is written with mode `0644`. The program never
changes the permissions of the output directory.

## License

MIT. See [LICENSE](LICENSE).
