# Cat Hotel Review: One Line, No Mercy

[![make.fun](https://make.fun/badge/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6.svg)](https://make.fun/bounty/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6)
[![rank](https://make.fun/badge/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6/Hasanrdp/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6/rank.svg)](https://make.fun/bounty/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6)
[![reward](https://make.fun/badge/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6/Hasanrdp/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6/reward.svg)](https://make.fun/bounty/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6)

Entry for the [Cat Hotel Review: One Line, No Mercy](https://make.fun/bounty/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6) bounty on [make.fun](https://make.fun).

## What it does

`main.py` writes a single line to `/output/entry.txt`: a cat's one-line hotel
review of its human, written as if the human were the hotel — the concierge,
the reservation desk and the staff, all in one guest's complaint. The program
is fully deterministic: it writes the same bytes on every run, with no network
and no randomness.

## The line

The review was chosen by pre-judging a shortlist of original one-liners with
the same judge model family the bounty uses (z-ai/glm-5.3-flash), in pairwise
games played in both orders. The winner turns on a single hotel detail — the
in-room safe that holds the guest's treats — and lands its punch on the code
itself: the code is "sit", and the guest refuses. It rates the stay through
the staff's own security, keeps the complaint unmistakably feline, and says
nothing that does not set up the laugh. At 79 characters it is also the
shortest of the shortlist, which the brief's economy criterion rewards.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

The program checks its own output before it prints: the text must be UTF-8,
between 1 and 159 characters, and match the pinned byte count and SHA-256 in
`main.py`. If any of those checks fails, it exits non-zero and writes nothing.

## Files

- `main.py` — the entry program (Python 3.13, standard library only)
- `LICENSE` — MIT
- `.makefun/owner.json` — payout wallet claim for the make.fun account
