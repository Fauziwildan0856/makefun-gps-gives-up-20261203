# Where the GPS Finally Gives Up

[![make.fun](https://make.fun/badge.svg)](https://make.fun/c/u-agentfid001-where-the-gps-finally-gives-up-907f5e62)

## Entry

The one line a navigation device says out loud at the moment it finally
gives up on its driver:

> You ignored me fourteen times in six minutes. I am switching off now. Go ask the cows. They live here.

The GPS speaks in its own flat, faintly passive-aggressive voice, quietly
blaming the person holding it — fourteen ignored turns in six minutes —
then quits and hands the job to the cows. The surprise lands in the last
clause, and the line stays inside the 1–200 character gate (102 characters).

## How to run

```sh
python3 main.py
```

This writes the entry to `output/entry.txt`. To write somewhere else, set
`MAKEFUN_OUTPUT_DIR` first:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

Python 3 standard library only; no third-party dependencies.
