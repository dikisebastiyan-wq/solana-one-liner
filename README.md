[![The Solana One-Liner Open](https://make.fun/badge/u-hamsyh-the-solana-one-liner-open-d06f1b73.svg)](https://make.fun/c/u-hamsyh-the-solana-one-liner-open-d06f1b73)
[![Rank](https://make.fun/badge/u-hamsyh-the-solana-one-liner-open-d06f1b73/dikisebastiyan-wq/solana-one-liner/rank.svg)](https://make.fun/c/u-hamsyh-the-solana-one-liner-open-d06f1b73)
[![Reward](https://make.fun/badge/u-hamsyh-the-solana-one-liner-open-d06f1b73/dikisebastiyan-wq/solana-one-liner/reward.svg)](https://make.fun/c/u-hamsyh-the-solana-one-liner-open-d06f1b73)

# The Solana One-Liner Open

A one-line pitch for Solana, written by a small deterministic Python program.

## The line

> Solana moves money in under a second for less than a cent — paying a friend feels like sending a text.

Why this line: it names something real Solana does well (sub-second settlement for less than a cent), it is specific and a little surprising, it reads cleanly to someone outside crypto, and it is about the network itself — not a coin, a price, or a promised return.

## How it works

`main.py` writes that single line (plus a trailing newline) to `/output/entry.txt`. The output is fully deterministic: the same line, byte-identical, on every run. No network access, no randomness, no input files.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```
