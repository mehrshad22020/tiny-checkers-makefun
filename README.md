# tiny-checkers-4kb

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/mehrshad22020/tiny-checkers-4kb/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/mehrshad22020/tiny-checkers-4kb/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A checkers (English draughts) engine in a single 4,063-byte Python file: negamax alpha-beta search with PVS, a transposition table and capture extensions (a leaf is never a capture position), a calibrated evaluation (man 100, king 150, piece-square terms, and a trade term that grows a material lead as pieces come off), and a deterministic whole-trial node governor instead of a clock, so a replayed trial repeats every move.

## Measured results

Local `grade-local --driver process`, 1 practice trial (24 games vs the house
ladder): **Elo 1000** (5 wins, 8 losses, 11 draws), 101 s of thinking of the
360 s budget, replay matched byte for byte. It beats depth-4, draws/loses vs
depth-6, and loses to depth-8.

Three tuned variants were graded on the same trial and all scored lower, so
this version ships unchanged:

- king 300 + 25M-node budget: Elo 510 — invalid. The budget burned the whole
  360 s thinking clock, so every later game was lost on time and the replay
  diverged (nondeterministic). Never size the node budget past ~200 s of
  thinking.
- king 300 + 16M nodes: Elo 921 — deterministic, but draw-heavy (17 draws,
  stuck at depth-4); king 300 plus the trade term (tuned for king 150)
  over-rewards simplifying into drawn king endgames.
- king 150 + 16M nodes: Elo 960 — deterministic; the extra nodes did not buy
  Elo on one trial.

## Run it

```sh
MAKEFUN_ENV_URL=<game environment url> python3 main.py
```

Python 3.13, standard library only. No model calls, no randomness, no wall
clock in the search — the node governor is the only budget, so two runs of
the same trial play the same moves.

---

<sub>Entered on [make.fun](https://make.fun/?ref=t58rzhc9&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
