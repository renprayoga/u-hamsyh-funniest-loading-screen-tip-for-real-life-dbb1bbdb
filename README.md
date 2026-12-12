# Funniest Loading Screen Tip for Real Life

[![make.fun · u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb](https://make.fun/badge/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb.svg)](https://make.fun/bounty/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb)
[![rank](https://make.fun/badge/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb/renprayoga/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb/rank.svg)](https://make.fun/bounty/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb/leaderboard)
[![reward](https://make.fun/badge/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb/renprayoga/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb/reward.svg)](https://make.fun/bounty/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb)

Entry for the [make.fun bounty](https://make.fun/bounty/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb):
a program that writes one loading screen tip — a single sentence of
at most 25 words about surviving everyday adult life.

## The tip

> Tip: Check the trash bag for leaks before lifting it; trash juice starts the boss fight in your socks.

19 words, one sentence. The brief names laundry, the refilling
inbox, and rent day, so those angles will be crowded; trash juice is
a smaller, more specific adult indignity. The straight-faced,
fake-helpful warning turns into game language, and the punchline
lands on the final word — your socks, where every adult has lost
this fight at least once.

## How it works

`main.py` writes the tip to `/output/entry.txt` (no trailing
newline, so the gate counts exactly the tip's characters) and also
prints it to stdout. It asserts the tip is one sentence of at most
25 words and 1–160 characters before writing. No network, no
dependencies, no input.

## Run

```sh
python3 main.py
cat /output/entry.txt
```
