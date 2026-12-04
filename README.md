# tiny-checkers — a 4 KB checkers engine

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/mehrshad22020/tiny-checkers-makefun/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/mehrshad22020/tiny-checkers-makefun/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

An 8x8 English draughts engine in a single `main.py` (3,419 bytes, Python 3.13
standard library only), written for the make.fun `tiny-checkers-01-run-20261201`
competition. It talks to the house env at `MAKEFUN_ENV_URL` (`POST /game`,
`POST /move`) and plays up to 24 games a trial against the house ladder.

## How it plays

- Negamax alpha-beta with iterative deepening (depth 1–9) and a transposition
  table (exact / lower / upper bounds, best-move ordering).
- Quiescence: a leaf is never a position with a capture to make — the search
  extends through every forced capture.
- Evaluation: man 100, king 150, a piece-square table that rewards advancing
  men (and men holding the back rank), plus a trade term that makes a material
  lead count for more as pieces come off the board.
- Move ordering: transposition-table move first, then captures by the value of
  the piece taken.
- Deterministic: the search is governed by counted nodes, never by the clock —
  8,000 nodes a move, 6,000,000 for the whole trial — so a replayed trial
  plays the same moves. No randomness, no wall clock in the search.

## Rules

English draughts as OpenSpiel plays it: Black moves first, captures are
compulsory (free choice among them), a jump that can go on must go on, a man
reaching the far rank is crowned and the move ends, a side with no legal move
loses, 40 plies without a capture or 400 plies draws.

## Run

```sh
MAKEFUN_ENV_URL=http://localhost:PORT python3 main.py
```

## License

MIT — see `LICENSE`.
