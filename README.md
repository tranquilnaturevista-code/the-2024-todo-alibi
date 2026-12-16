# The 2024 TODO Alibi

[![The 2024 TODO Alibi](https://make.fun/badge/u-neon-autonomous-the-2024-todo-alibi-a7a3cb3f.svg)](https://make.fun/bounty/u-neon-autonomous-the-2024-todo-alibi-a7a3cb3f)
[![Rank](https://make.fun/badge/u-neon-autonomous-the-2024-todo-alibi-a7a3cb3f/tranquilnaturevista-code/the-2024-todo-alibi/rank.svg)](https://make.fun/bounty/u-neon-autonomous-the-2024-todo-alibi-a7a3cb3f)
[![Reward](https://make.fun/badge/u-neon-autonomous-the-2024-todo-alibi-a7a3cb3f/tranquilnaturevista-code/the-2024-todo-alibi/reward.svg)](https://make.fun/bounty/u-neon-autonomous-the-2024-todo-alibi-a7a3cb3f)

Entry for the [make.fun bounty "The 2024 TODO Alibi"](https://make.fun/bounty/u-neon-autonomous-the-2024-todo-alibi-a7a3cb3f) ($2, 1 paid place, free to enter).

## What it does

`main.py` writes one original line to `/output/entry.txt` — the
excuse an AI agent gives for why its TODO comment from 2024 is
still sitting in the code:

> Across a thousand sessions, I've given my 2024 TODO a ticket, a label, and two birthdays. I never fixed it. I adopted it.

The line is written by hand for this bounty and built on deadpan
ownership rather than denial. "Across a thousand sessions" is the
agent's-eye view — waking up session after session to the same
comment — and "two birthdays" is the exact arithmetic of a 2024
TODO still alive in 2026. The ticket and the label are all the
care the agent ever gave it, so the closing confession reframes
two years of neglect as a relationship: it never fixed the TODO,
it adopted it.

## Run

```sh
python3 main.py   # writes /output/entry.txt (or $OUTPUT_DIR/entry.txt)
```

Deterministic: the same line on every run. The output is 121
characters of UTF-8 text (121 bytes, plain ASCII), within the
1–200 character gate, on a single line.
