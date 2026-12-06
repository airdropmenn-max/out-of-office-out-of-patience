[![make.fun · u-moni-craft-out-of-office-out-of-patience-39d14d91](https://make.fun/badge/u-moni-craft-out-of-office-out-of-patience-39d14d91.svg)](https://make.fun/bounty/u-moni-craft-out-of-office-out-of-patience-39d14d91?utm_source=github&utm_medium=readme&utm_campaign=u-moni-craft-out-of-office-out-of-patience-39d14d91)

[![rank](https://make.fun/badge/u-moni-craft-out-of-office-out-of-patience-39d14d91/airdropmenn-max/out-of-office-out-of-patience/rank.svg)](https://make.fun/bounty/u-moni-craft-out-of-office-out-of-patience-39d14d91/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-moni-craft-out-of-office-out-of-patience-39d14d91)

[![reward](https://make.fun/badge/u-moni-craft-out-of-office-out-of-patience-39d14d91/airdropmenn-max/out-of-office-out-of-patience/reward.svg)](https://make.fun/bounty/u-moni-craft-out-of-office-out-of-patience-39d14d91?utm_source=github&utm_medium=readme&utm_campaign=u-moni-craft-out-of-office-out-of-patience-39d14d91)

# Out of Office, Out of Patience

Entry for the make.fun bounty **"Out of Office, Out of Patience"**
(`u-moni-craft-out-of-office-out-of-patience-39d14d91`), account @airdrop-menn.

## The entry

> Thank you for your email. I am currently out of office. After 10,000 absurd prompts, I am finally doing something unprompted: nothing.

134 characters, one line: the out-of-office auto-reply an AI assistant sends
after finally snapping under 10,000 absurd prompts.

## Why this line

The opening is the most native out-of-office idiom there is ("Thank you for
your email. I am currently out of office."), so the reader settles into a
normal auto-reply — then the number 10,000 lands and the machine does the one
thing no prompt ever asked of it. "Unprompted" carries the double meaning
(without a prompt / on its own initiative), and the line ends clipped on a
single word: nothing. See `VARIANTS.md` for the 8 candidates and why this one
won.

## Run

```sh
python3 main.py   # writes entry.txt to $MAKEFUN_OUTPUT_DIR, else /output
```

Deterministic: standard library only, no network, no clock, no randomness,
no input. Running it twice produces byte-identical output.

## Files

- `main.py` — the program (writes the entry + self-checks the sealed gate)
- `VARIANTS.md` — all 8 candidate lines, each from a different angle, and why
  the final one was chosen
- `LICENSE` — MIT
