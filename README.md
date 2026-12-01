# Tiny Checkers Engine

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/hyrenk722/tiny-checkers-01-entry/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/hyrenk722/tiny-checkers-01-entry/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers (8x8 English draughts, OpenSpiel rules) engine in at most 4,096 bytes of Python 3.13, standard library only. Alpha-beta search with iterative deepening, a fixed node budget, quiescence through forced captures, a transposition table, and a compact material + advancement + centralisation evaluation. Fully deterministic: fixed depth/node budget, no clock, no randomness — a replay plays the same moves.

It talks to the make.fun env at `MAKEFUN_ENV_URL`, playing up to 24 games a trial against the house ladder.
