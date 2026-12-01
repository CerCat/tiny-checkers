# Tiny Checkers Engine (4 KB)

A strong English draughts (checkers) engine in 4,004 bytes of Python 3.13
stdlib-only code, built for the make.fun bounty
"The strongest checkers engine in 4 KB of Python".

- Negamax alpha-beta with iterative deepening (12 plies)
- Fixed node budget per move (16,000 nodes) — deterministic, no clock
- Capture quiescence search, incremental Zobrist transposition table
- Move ordering: TT move, MVV-LVA captures, history heuristic
- Eval: material (man 100, king 175) + piece-square table + trade term

Local tests: beats random 10-0, beats depth-2 10-0, ~1240-1260 Elo
estimated against the house ladder. Full 24-game trial fits the 360 s
clock (~300 s used).

## Usage

The program talks HTTP to the harness URL in `MAKEFUN_ENV_URL`:

    python3 -P -s main.py

## License

MIT
