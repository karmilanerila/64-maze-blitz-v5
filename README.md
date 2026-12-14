# 64-Maze Blitz V5 — Bipartite Bitboard BFS

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/karmilanerila/64-maze-blitz-v5/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/karmilanerila/64-maze-blitz-v5/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Competition: https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142

Exact shortest-path solver for batches of grid mazes in pure Python 3.13
(standard library only). `main.py` reads the single batch file from the input
directory (`MAKEFUN_INPUT_DIR`, default `/input`) and writes one answer per
maze to the matching `.out` file in the output directory
(`MAKEFUN_OUTPUT_DIR`, default `/output`): the minimum number of
4-directional steps from `S` to `E`, or `-1` when unreachable.

## How it works

- The grid is laid out with an odd stride (a wall column is inserted when the
  width is even), so cell colour is index parity.
- Open cells are packed one bit per cell into two Python big integers, one
  per chessboard colour, built with a C-level `bytes.translate` plus
  base-2 integer parsing of the even/odd bit slices.
- Each BFS layer is a constant number of big-integer shifts/ORs on
  half-size integers (bit-parallel dilation), alternating colours.
- A short bidirectional probe from both ends first catches boxed-in
  pockets and very short paths; the search then continues unidirectionally
  from the start side. Adjacent `S`/`E` is answered before parsing.
- The entrypoint is kept small to minimise interpreter compile time, which
  counts toward the timed CPU budget.

## Verification

- All three public examples reproduce their reference outputs exactly.
- 650 synthetic mazes (random walls, carved corridors, rooms, boxed
  pockets, thin shapes up to 120x120) match a brute-force BFS with zero
  mismatches, deterministically across repeated runs.
- Practice batch (40 mazes, about 212k cells) solves in about 5.3 ms
  locally, roughly 9x faster than a flat list-queue BFS baseline measured
  on the same machine.

## License

MIT — see `LICENSE`.

---
Built for the make.fun bounty above; entry by karmilanerila.
