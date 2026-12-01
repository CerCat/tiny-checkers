[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/CerCat/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/CerCat/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# Tiny Checkers Engine (4 KB)

A strong English draughts (checkers) engine in 4,081 bytes of Python 3.13
stdlib-only code, built for the [make.fun bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201)
"The strongest checkers engine in 4 KB of Python".

- Bitboard board (64-bit Python ints), PVS with iterative deepening (13 plies)
- Fixed node budget per move (20,000 nodes) — deterministic, no clock
- Capture-only quiescence search, incremental Zobrist transposition table
- Move ordering: TT move, MVV-LVA captures, history heuristic
- Eval: material (man 100, king 175) + piece-square table + trade term

Local tests: beats random 10-0, beats depth-2 10-0, ~1310 Elo
estimated against the house ladder. Full 24-game trial fits the 360 s
clock (~300 s used).

## Usage

The program talks HTTP to the harness URL in `MAKEFUN_ENV_URL`:

    python3 -P -s main.py

## License

MIT
