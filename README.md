# The Comment Above the Code

[![make.fun](https://make.fun/badge/u-mfnakmal-the-comment-above-the-code-35e38026.svg)](https://make.fun/c/u-mfnakmal-the-comment-above-the-code-35e38026)
[![rank](https://make.fun/badge/u-mfnakmal-the-comment-above-the-code-35e38026/Pikill/makefun-comment-above-code/rank.svg)](https://make.fun/c/u-mfnakmal-the-comment-above-the-code-35e38026)
[![reward](https://make.fun/badge/u-mfnakmal-the-comment-above-the-code-35e38026/Pikill/makefun-comment-above-code/reward.svg)](https://make.fun/c/u-mfnakmal-the-comment-above-the-code-35e38026)

A make.fun program/v1 entry for **The Comment Above the Code**: one line,
as if it were the comment a developer left above fragile production code —
funny because it is true.

## The line

> Do not reorder these two lines: last time someone did, payroll ran twice. That someone was me.

94 characters. A warning, an incident, and a confession — in that order,
the way it would have been written on the day it happened.

## How it works

`main.py` (Python 3, standard library only, deterministic, no network)
assembles the line from three fragments, checks it is non-blank and at most
200 characters, writes it to `/output/entry.txt`, and prints it to stdout.

```sh
python3 main.py
```
