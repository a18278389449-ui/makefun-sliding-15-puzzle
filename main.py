import sys, heapq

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

def solve(board):
    # board: tuple of 16 ints, 0 = blank, goal 1..15,0
    goal = tuple(range(1, 16)) + (0,)
    if board == goal:
        return 0
    # solvability: inversions + blank row from bottom
    tiles = [x for x in board if x]
    inv = sum(1 for i in range(len(tiles)) for j in range(i + 1, len(tiles)) if tiles[i] > tiles[j])
    blank_row_from_bottom = 4 - (board.index(0) // 4)
    if (inv + blank_row_from_bottom) % 2 == 0:
        return -1
    # goal positions
    grow = [0] * 16; gcol = [0] * 16
    for i, v in enumerate(goal):
        grow[v], gcol[v] = divmod(i, 4)
    # Manhattan distance table tile x pos
    md = [[0] * 16 for _ in range(16)]
    for v in range(1, 16):
        for p in range(16):
            r, c = divmod(p, 4)
            md[v][p] = abs(r - grow[v]) + abs(c - gcol[v])

    def heuristic(b):
        h = 0
        for p, v in enumerate(b):
            if v:
                h += md[v][p]
        # linear conflicts: rows
        for r in range(4):
            row = [b[r * 4 + c] for c in range(4)]
            tiles_r = [v for v in row if v and grow[v] == r]
            for i in range(len(tiles_r)):
                for j in range(i + 1, len(tiles_r)):
                    if gcol[tiles_r[i]] > gcol[tiles_r[j]]:
                        h += 2
        for c in range(4):
            col = [b[r * 4 + c] for r in range(4)]
            tiles_c = [v for v in col if v and gcol[v] == c]
            for i in range(len(tiles_c)):
                for j in range(i + 1, len(tiles_c)):
                    if grow[tiles_c[i]] > grow[tiles_c[j]]:
                        h += 2
        return h

    start_h = heuristic(board)
    # A*: (f, g, board)
    heap = [(start_h, 0, board)]
    best_g = {board: 0}
    while heap:
        f, g, b = heapq.heappop(heap)
        if b == goal:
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
                heapq.heappush(heap, (ng + heuristic(nb), ng, nb))
    return -1

def main():
    data = sys.stdin.read().strip().replace(",", " ").split()
    nums = []
    for tok in data:
        try:
            nums.append(int(tok))
        except ValueError:
            pass
    # take last 16 numbers if extra header present, else first 16
    if len(nums) > 16:
        nums = nums[-16:]
    if len(nums) != 16 or sorted(nums) != list(range(16)):
        # not a real board: wrong count, duplicates, or tiles out of range
        print(-1)
        return
    print(solve(tuple(nums)))

if __name__ == "__main__":
    main()
