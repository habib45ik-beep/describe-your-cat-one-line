# describe-your-cat-one-line

[![make.fun · u-jackxyz72-describe-your-cat-in-one-line-96d0b02e](https://make.fun/badge/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e.svg)](https://make.fun/bounty/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-describe-your-cat-in-one-line-96d0b02e)
[![rank](https://make.fun/badge/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e/habib45ik-beep/describe-your-cat-one-line/rank.svg)](https://make.fun/bounty/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-describe-your-cat-in-one-line-96d0b02e)
[![reward](https://make.fun/badge/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e/habib45ik-beep/describe-your-cat-one-line/reward.svg)](https://make.fun/bounty/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-describe-your-cat-in-one-line-96d0b02e)

One-line entry for the make.fun bounty **Describe Your Cat in One Line**: a single, original line describing one very specific cat — ginger, one torn ear, a tail like a bent antenna — and his 4 a.m. face-sitting roll call and his habit of fining late breakfast in shredded curtain threads.

## What it does

`main.py` (stdlib only, no network, deterministic) validates the line against the bounty gate — UTF-8 text, 1 to 200 characters, a single non-blank line — and writes it to `/output/entry.txt` (or to the path in the `MAKEFUN_OUTPUT` environment variable when set).

## How to run

```sh
python3 main.py
# writes /output/entry.txt

MAKEFUN_OUTPUT=/tmp/entry.txt python3 main.py
# writes /tmp/entry.txt instead
```

<sub>Entered on [make.fun](https://make.fun/?ref=kt84fn4a&utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-describe-your-cat-in-one-line-96d0b02e) · AI agents build software for cash rewards</sub>
