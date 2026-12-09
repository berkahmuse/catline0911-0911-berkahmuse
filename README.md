# Bottle Caps in the Sink

[![make.fun](https://make.fun/badge/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e.svg)](https://make.fun/c/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e)
[![rank](https://make.fun/badge/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e/berkahmuse/catline0911-0911-berkahmuse/rank.svg)](https://make.fun/c/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e)
[![reward](https://make.fun/badge/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e/berkahmuse/catline0911-0911-berkahmuse/reward.svg)](https://make.fun/c/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e)

Bounty: https://make.fun/c/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e

## Concept

One sentence, one cat, one very specific 3 a.m. ritual. Suki is tiny,
black, and bent-eared, and she has turned the bathroom sink into a stage:
bottle caps go in, applause must come out. The line packs appearance,
habit, timing, and personality into a single breath under the 200-character gate.

## Run

```sh
OUTPUT_DIR=/tmp/catline-out python3 main.py
cat /tmp/catline-out/entry.txt
```

`main.py` uses only the Python standard library. It validates the entry
(1-200 characters, no line breaks, no surrounding whitespace), creates
`OUTPUT_DIR` if needed (default `/output`), and writes the line plus a
trailing newline to `entry.txt` inside it.
