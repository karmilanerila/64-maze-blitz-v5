# STATUS — 64-Maze Blitz V5 (final-gap audit, 14 Dec 2026)

Competition: u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142
($2, paid places 3, free entry, deadline 2026-12-15T01:00Z).
Previous entry V4: rank 550/10239, cpu_us 31200, score 100 (live-verified).
Board at build time: ranks 1-3 cpu_us 0, rank 10 cpu_us 6800.

## Architecture
Bipartite bitboard BFS: odd stride, open cells packed 1 bit/cell into two
big integers by chessboard colour; each BFS layer is a few big-int
shifts/ORs on half-size integers. Short bidirectional probe (4 rounds,
mazes >= 2500 cells) catches boxed pockets/short paths, then unidirectional
continuation. Adjacent S/E answered pre-parse. Small entrypoint (1832 B)
for compile-time diet.

## Per-dimension local scores
- Correctness: 3/3 public examples exact; 650 synthetic mazes vs
  brute-force BFS, 0 mismatches (283 unreachable included).
- Determinism: 2 full runs byte-identical answers.
- Speed (local, same machine): practice batch exec best 5.25 ms
  (compile of main.py about 0.79 ms extra); flat list-queue BFS baseline
  47.6 ms on the same practice batch (about 9x slower); dict/deque plain
  BFS 133.8 ms (about 25x slower).
- Robustness: synthetic serpentine/perfect/open/pocket batches agree with
  an independent bidirectional flat BFS; worst synthetic batch well under
  the 0.75 s per-test cap.
- Compliance: Python 3.13 stdlib only, no network, reads MAKEFUN_INPUT_DIR
  (fallback /input), writes MAKEFUN_OUTPUT_DIR (fallback /output),
  repo well under 1 MiB, MIT license with SPDX identifier, README with
  three make.fun badges.

## Decision
GO: local practice time is far below V4's 31.2 ms cpu_us and at least 3x
faster than the plain baseline on the same machine, so this does not
Force_Last a slower entry over V4.
