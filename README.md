# Tiny Checkers Engine

An original 8x8 English draughts (OpenSpiel rules) engine in under 4 KB of standard-library Python 3.13.

## How it plays
- **Board**: 36-bit padded bitboard with guard bits for wrap-free diagonal shifts (`+4, +5, -4, -5`) and fast `int.bit_count()` evaluation.
- **Rules**: Compulsory captures, multi-jump sequences, crowning ends the move, 40-ply no-capture draw (checked before lack of moves), and 400-ply cap.
- **Search**: Deterministic iterative-deepening Principal Variation Search (PVS) with alpha-beta pruning, transposition table, capture-only quiescence, killer/history ordering, single-reply extensions, and late-move reductions under a fixed node budget (no clock reads).
- **Eval**: Material (man 100, king 150), back-rank safety, advancement, promotion threats, center/rim control, connected men, step mobility, trade-down bonus, and endgame king herding.

## Testing
Run against the competition dev kit:
```bash
node cli/makefun.mjs grade-local --kit . --bot /path/to/repo --driver process --instances 1
```
