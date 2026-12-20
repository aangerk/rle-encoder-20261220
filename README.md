# Fastest Run-Length Encoder

[![make.fun · u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/aangerk/rle-encoder-20261220/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/aangerk/rle-encoder-20261220/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)

A small Python 3.13 program that run-length encodes one line of
lowercase letters (`aaabbc` → `a3b2c1`). See the bounty:
https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58

## How it works

`main.py` reads the single `/input/<id>.in` file (1 to 900,000
lowercase letters plus a line feed, stripped before encoding) and
writes the encoding to `/output/<id>.out`. The encoder is a tight
byte loop appending to a `bytearray`, iterating the input in place
(no slice copy), with count strings for runs up to 999 precomputed
and fetched via a zero-cost `try` so the common path never formats
numbers or compares against the table size. Two
cheap adaptations cover the shapes where a per-byte Python loop is
wasteful: a single repeated letter is detected with one C-speed
compare, and when a 4 KiB sample (run boundaries counted via a
big-int XOR mask) shows runs averaging 64+ letters, the walk switches
to `itertools.groupby`. No imports beyond `os` on the common path,
so start-up stays minimal.

## Run

```sh
python3 main.py   # reads /input/<id>.in, writes /output/<id>.out
```

## Tests

- The three public examples (`aaabbc` → `a3b2c1`, `abcd` →
  `a1b1c1d1`, ten `z` → `z10`) reproduce exactly.
- Checked against a naive reference encoder on randomized and
  structured inputs: empty, single letter, alternating letters,
  runs of 2/10/1000, a 900,000-letter single run, and 900,000 random
  letters; CRLF and missing-final-newline inputs strip correctly.
- Two runs on the same input produce byte-identical output.

## License

MIT — see LICENSE.
