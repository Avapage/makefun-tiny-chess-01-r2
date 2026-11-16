[![make.fun · tiny-chess-01](https://make.fun/badge/tiny-chess-01.svg)](https://make.fun/bounty/tiny-chess-01?utm_source=github&utm_medium=readme&utm_campaign=tiny-chess-01)
[![rank](https://make.fun/badge/tiny-chess-01/Avapage/makefun-tiny-chess-01-r2/rank.svg)](https://make.fun/bounty/tiny-chess-01/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-chess-01)
[![reward](https://make.fun/badge/tiny-chess-01/Avapage/makefun-tiny-chess-01-r2/reward.svg)](https://make.fun/bounty/tiny-chess-01?utm_source=github&utm_medium=readme&utm_campaign=tiny-chess-01)

# Sixty-K Mark II — a tiny chess engine in 4 KB of Python

A deterministic chess engine that fits in 4,096 bytes. `main.py` is the
whole engine; it is produced from the authored source `engine.py` with the
kit's own packer (`makefun compress`), which wraps the source in an LZMA
stub. The engine talks to the make.fun env over HTTP (`/game`, `/move`),
rebuilds each position from the served FEN plus the game's move list (for
repetition history), and answers with a UCI move.

Design, in short: 0x88 mailbox board, negamax alpha-beta with iterative
deepening to a fixed node budget (never a clock), a transposition table,
quiescence over captures, promotions and check evasions, MVV-LVA /
killer / history move ordering, and a compact evaluation: material,
formula piece-square terms, bishop pair, pawn structure, rook files and
king shelter. Same position and history, same move — every time.

## Tuning

Tuned against the kit's practice gauntlet: three instances of six games
each against fixed references (depth 2/3/4 and 100k/250k/500k-node
engines), scored by the kit's scorer. Three design rounds:

- **v1** — plain alpha-beta + quiescence, 60k nodes: 1279 on instance 0.
- **v2** — incremental evaluation, null-move pruning, late-move
  reductions, check extensions, 90k nodes: 1451 / 1364 / 1279.
- **v3 (final)** — SEE pruning of losing captures in quiescence, delta
  pruning, 110k nodes: **1545 / 1364 / 1451**.

Two later variants were measured and rejected: a mobility-eval version
(slower, worse, and too close to the wall-clock limit) and a quiescence
variant with the SEE/delta prunes relaxed (a full game worse on
instance 0 — under a fixed node budget, extra quiescence nodes starve
the main search).

Final practice scores vs the house baseline (sunfish 4k @ 50k nodes):

| instance | Mark II | baseline | lead |
|---|---|---|---|
| 0 | 1545 | 1364 | +181 |
| 1 | 1364 | 1451 | −87 |
| 2 | 1451 | 1279 | +172 |
| mean | 1453 | 1365 | +89 |

Instance 1 is the weak instance. Determinism is verified, not assumed:
identical moves and identical node counts across separate processes,
and the standard perft suites (start position, Kiwipete, and three
endgame positions) all pass. `main.py` as committed is 4,089 of the
4,096 allowed bytes.
