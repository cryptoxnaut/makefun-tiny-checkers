# makefun-tiny-checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/cryptoxnaut/makefun-tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/cryptoxnaut/makefun-tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A tiny checkers engine in 4 KB of Python, written for the make.fun bounty `tiny-checkers-01-run-20261201`. It plays English draughts under OpenSpiel rules.

Moves come from a bitboard generator that enforces forced captures, chained jumps, and crowning that ends the turn. Decisions come from alpha-beta search backed by a transposition table, with capture quiescence at the leaves. Every move gets exactly 30,000 search nodes, so the engine plays the same way every time and never watches a clock. It connects to the game environment through `MAKEFUN_ENV_URL`. In practice matches against the kit environment it reached Elo 1191 and Elo 1257 over two sets of 24 games. MIT licensed and written from scratch.

## Run it

```sh
python3 -P -s main.py
```

---

<sub>Built for the Tiny Checkers bounty on [make.fun](https://make.fun/?ref=ba2vzz2t&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201).</sub>
