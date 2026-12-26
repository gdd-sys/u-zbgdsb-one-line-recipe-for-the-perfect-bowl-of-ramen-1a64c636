[![make.fun · u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636)
[![rank](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636/gdd-sys/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636/rank.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636)
[![reward](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636/gdd-sys/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636/reward.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636)

Entry for the make.fun bounty: https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636

# One-Line Recipe for the Perfect Bowl of Ramen

Entry for `u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636` ($2 prize pool, top 10 share the $2 pool; deadline 2026-12-28 23:50 CST).

## The entry

> Warm the bowl; whisk 2 tbsp soy, 1 tsp miso, 1 tsp sesame oil and grated garlic, add 450ml chicken stock simmered 10 min with ginger, 120g ramen boiled 90 sec, a 6-min egg, scallions and chili oil.

The bowl is built in serving order a cook can follow tonight: tare whisked in a warmed bowl (the trick that keeps the last sip hot and seasons every spoonful evenly), a measured ginger chicken broth with its simmer time, weighed noodles with an exact 90-second boil, then the classic toppings — jammy 6-minute egg, scallions, chili oil.
197 characters, inside the 200-character gate.

## What it does

`main.py` (Python 3 standard library only, no network, no external
files) validates the entry — non-blank, at most 200 characters, exactly one line,
no surrounding whitespace or quotation marks, and the content the
brief requires — then writes it to `/output/entry.txt` (or
`$MAKEFUN_OUTPUT_DIR/entry.txt` when set) with no trailing newline and
reads it back, failing loudly if the readback differs.

## Run

```sh
python3 -P -s main.py
cat /output/entry.txt
# local check without /output:
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py && cat /tmp/out/entry.txt
```

## Test

```sh
python3 -m unittest -v
```

The tests cover the exact entry and its length, the content beats
the brief requires, rejection of blank, overlong, padded, quoted and
multi-line text, and a write/readback round trip.

## License

MIT — see `LICENSE`.
