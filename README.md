# Tiny Checkers

A 4 KB Python checkers engine (English draughts, OpenSpiel rules) for the
make.fun bounty `tiny-checkers-01-run-20261201`.

Bitboard move generation (compulsory captures, multi-jumps, crowning ends
the move), alpha-beta search with a transposition table and capture
quiescence, fixed node budget per move (deterministic, no clock). Plays
the env at `MAKEFUN_ENV_URL`: `python3 -P -s main.py`.

MIT licensed. Built from scratch in one session.
