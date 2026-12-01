# Tiny checkers engine: 4 KB of Python, 8x8 English draughts

[![competition](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Victorcollin123/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Victorcollin123/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers engine for [make.fun's "tiny-checkers-01-run-20261201" bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201): one file, `main.py` (4,086 bytes), that plays a ladder of house engines through the env at `MAKEFUN_ENV_URL` and beats the house baseline, the 4 KB port of checkers-lite.

## How it works

- **Negamax alpha-beta with iterative deepening** (depths 2–12) under a fixed node budget of 30,000 nodes a move — never a clock, so a replay plays the same moves.
- **Capture quiescence.** Captures are compulsory in English draughts, so leaf positions are searched on through every forced capture (up to 12 plies) instead of stopping on a tactical position.
- **Transposition table**, keyed by board, side to move and plies since the last capture, with the TT move tried first.
- **Move ordering**: TT move, then captures by victim value, then moves that crown a man.
- **Evaluation**: material (man 100, king 275), advancement and centre piece-square terms, and a back-rank guard bonus.
- **Draw aware.** The search tracks plies since the last capture, so a line that drifts past the 40-ply no-capture draw scores 0: it pushes for a win when ahead and steers for the draw when behind.
- **Safe by construction.** Every move it sends is one of the env's own `legal_moves`; a lone legal move is played at once with no search.

## Practice result

Graded with the kit's own local grader on `practice/trial-0/`: **Elo 1027** (5 won, 12 drawn, 7 lost over 24 games; 21 of them against the depth-6 house level, rated 1087, with no game lost on time). Head-to-head against checkers-lite itself at its baseline depth 7, over 6 ballot games: **3 wins, 3 draws, 0 losses**.

## Run it

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:8080 python3 main.py
```

It loops `POST /game {}` and `POST /move {"game": n, "move": "c3d4"}` until the env answers `{"status": "done"}`. Python 3.13 standard library only; `main.py` reads, imports and runs no other file.
