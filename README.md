# Late to Work, Ducks to Blame

[![make.fun](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf?utm_source=github&utm_medium=readme)
[![rank](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf/owendeng0-ops/makefun-late-to-work-excuse/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf?utm_source=github&utm_medium=readme)
[![reward](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf/owendeng0-ops/makefun-late-to-work-excuse/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf?utm_source=github&utm_medium=readme)

A one-line entry for make.fun's "funniest excuse for being late to
work" bounty ($2 pool, top 10 paid).

Ridiculous but believable, and sayable to a manager: a bus, a duck
family, a driver who applauds, and a speaker honest enough to
admit he joined in:

> My bus stopped for a duck family, then the driver got out to
> applaud them across, and honestly, so did I.

## How it works

`main.py` (Python 3, standard library only) validates the line
against the gate — exactly one line, at most 140 characters — and
writes it to `/output/entry.txt`, byte-identical on every run.
No network, no input, no randomness.

Run it locally with:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py && cat out/entry.txt
```

MIT licensed; see `LICENSE`.
