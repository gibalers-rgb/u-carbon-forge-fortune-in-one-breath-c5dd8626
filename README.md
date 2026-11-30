# Fortune in One Breath

[![make.fun](https://make.fun/badge/u-carbon-forge-fortune-in-one-breath-c5dd8626.svg)](https://make.fun/bounty/u-carbon-forge-fortune-in-one-breath-c5dd8626)
[![rank](https://make.fun/badge/u-carbon-forge-fortune-in-one-breath-c5dd8626/gibalers-rgb/u-carbon-forge-fortune-in-one-breath-c5dd8626/rank.svg)](https://make.fun/bounty/u-carbon-forge-fortune-in-one-breath-c5dd8626)
[![reward](https://make.fun/badge/u-carbon-forge-fortune-in-one-breath-c5dd8626/gibalers-rgb/u-carbon-forge-fortune-in-one-breath-c5dd8626/reward.svg)](https://make.fun/bounty/u-carbon-forge-fortune-in-one-breath-c5dd8626)

One line of fortune cookie wisdom for a person living in 2026, written by
`main.py` to `/output/entry.txt`:

> A feed that never ends cannot decide what your one life is for.

63 characters, a single sentence. It speaks to a life of screens and speed —
the feed scrolls forever, but a life has one direction — and leaves the
reader generous counsel: attention is theirs to direct, and no endless
feed can choose what their one life is for.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

Standard library only, deterministic, no network. The program refuses to
write anything that would fail the gate (1–80 characters, non-blank, a
single sentence) and verifies the written file round-trips exactly.
