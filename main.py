"""Fastest solver for the 15-puzzle (4x4 sliding puzzle).

Reads 16 integers from stdin (0 = blank, goal is 1..15 followed by 0)
and prints the minimum number of moves, or -1 if the board is invalid
or unsolvable. Search is A* guided by Manhattan distance plus linear
conflicts, which is admissible and far stronger than Manhattan alone.
"""

import heapq
import sys

GOAL = tuple(range(1, 16)) + (0,)

# Precomputed blank-neighbour positions for each of the 16 cells, so the
# A* inner loop never repeats row/column bounds checks while expanding.
NEIGHBORS = []
for _p in range(16):
    _r, _c = divmod(_p, 4)
    NEIGHBORS.append(tuple(
        _nr * 4 + _nc
        for _dr, _dc in ((-1, 0), (1, 0), (0, -1), (0, 1))
        for _nr, _nc in ((_r + _dr, _c + _dc),)
        if 0 <= _nr < 4 and 0 <= _nc < 4
    ))
NEIGHBORS = tuple(NEIGHBORS)

# Goal row/column per tile, and Manhattan distance table tile x position.
GROW = [0] * 16
GCOL = [0] * 16
for _i, _v in enumerate(GOAL):
    GROW[_v], GCOL[_v] = divmod(_i, 4)
MD = [[0] * 16 for _ in range(16)]
for _v in range(1, 16):
    for _p in range(16):
        _r, _c = divmod(_p, 4)
        MD[_v][_p] = abs(_r - GROW[_v]) + abs(_c - GCOL[_v])


def is_solvable(board):
    """Parity check: inversions + blank row from bottom must be odd."""
    tiles = [x for x in board if x]
    inv = sum(
        1 for i in range(len(tiles)) for j in range(i + 1, len(tiles))
        if tiles[i] > tiles[j]
    )
    blank_row_from_bottom = 4 - (board.index(0) // 4)
    return (inv + blank_row_from_bottom) % 2 == 1


def heuristic(board):
    """Manhattan distance plus 2 per linear conflict (rows and columns)."""
    h = sum(MD[v][p] for p, v in enumerate(board) if v)
    for r in range(4):
        tiles_r = [v for v in board[r * 4:(r + 1) * 4] if v and GROW[v] == r]
        for i in range(len(tiles_r)):
            for j in range(i + 1, len(tiles_r)):
                if GCOL[tiles_r[i]] > GCOL[tiles_r[j]]:
                    h += 2
    for c in range(4):
        tiles_c = [board[r * 4 + c] for r in range(4)]
        tiles_c = [v for v in tiles_c if v and GCOL[v] == c]
        for i in range(len(tiles_c)):
            for j in range(i + 1, len(tiles_c)):
                if GROW[tiles_c[i]] > GROW[tiles_c[j]]:
                    h += 2
    return h


def solve(board):
    """Return the optimal move count via A*, or -1 if unsolvable."""
    if board == GOAL:
        return 0
    if not is_solvable(board):
        return -1
    # Tie-break equal f toward larger g (deeper nodes) to reach the goal
    # with fewer expansions; -g in the tuple gives that ordering.
    heap = [(heuristic(board), 0, 0, board)]
    best_g = {board: 0}
    while heap:
        _f, _neg_g, g, b = heapq.heappop(heap)
        if b == GOAL:
            return g
        if g > best_g.get(b, 1 << 30):
            continue
        z = b.index(0)
        for nz in NEIGHBORS[z]:
            lst = list(b)
            lst[z], lst[nz] = lst[nz], lst[z]
            nb = tuple(lst)
            ng = g + 1
            if ng < best_g.get(nb, 1 << 30):
                best_g[nb] = ng
                heapq.heappush(heap, (ng + heuristic(nb), -ng, ng, nb))
    return -1


def main():
    data = sys.stdin.read().strip().replace(",", " ").split()
    nums = []
    for tok in data:
        try:
            nums.append(int(tok))
        except ValueError:
            pass
    if len(nums) > 16:
        nums = nums[-16:]
    if len(nums) != 16 or sorted(nums) != list(range(16)):
        # Not a real board: wrong count, duplicates, or tiles out of range.
        print(-1)
        return
    print(solve(tuple(nums)))


if __name__ == "__main__":
    main()
