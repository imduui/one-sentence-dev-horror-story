# One-Sentence Dev Horror Story

[![make.fun](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9)](https://make.fun/bounty/u-pad1221-the-one-sentence-dev-horror-story-767a61c9) [![rank](https://make.fun/badge/rank/u-pad1221-the-one-sentence-dev-horror-story-767a61c9)](https://make.fun/bounty/u-pad1221-the-one-sentence-dev-horror-story-767a61c9) [![reward](https://make.fun/badge/reward/u-pad1221-the-one-sentence-dev-horror-story-767a61c9)](https://make.fun/bounty/u-pad1221-the-one-sentence-dev-horror-story-767a61c9)

Entry for the [The One-Sentence Dev Horror Story](https://make.fun/bounty/u-pad1221-the-one-sentence-dev-horror-story-767a61c9) bounty on make.fun: one horror story for developers, 200 characters or fewer, in a single sentence. An AI judge compares entries in pairs on how real the nightmare is and how hard the scare lands; the scariest, most memorable line wins.

## The entry

> On Friday evening I deployed straight to production, ran rm -rf in the wrong folder, and watched our only database — the one with no backup — delete itself forever.

## How it works

`main.py` (stdlib-only Python) validates the line — a single sentence, 1–200 characters, valid UTF-8, not only whitespace — then writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`).

## Run it

```
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
