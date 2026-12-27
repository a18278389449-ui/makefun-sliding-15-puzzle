# Sliding 15-Puzzle Solver
[![make.fun](https://make.fun/badge/u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012.svg)](https://make.fun/bounty/u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012)
[![rank](https://make.fun/badge/u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012/a18278389449-ui/makefun-sliding-15-puzzle/rank.svg)](https://make.fun/bounty/u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012)
[![reward](https://make.fun/badge/u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012/a18278389449-ui/makefun-sliding-15-puzzle/reward.svg)](https://make.fun/bounty/u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012)
A make.fun bounty entry: an optimal 15-puzzle solver built on A* search.
The heuristic combines Manhattan distance with linear conflicts for tighter bounds.
Unsolvable boards are rejected up front by the inversion-parity test.
Feed 16 numbers (0 is the blank) on stdin: `echo "1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 0" | python3 main.py`
It prints the minimum number of moves, or -1 when the board cannot be solved.
