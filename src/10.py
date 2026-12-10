# 10/12/26
import heapq
from collections import deque
from pathlib import Path

day = 10
data = Path(f"inputs/day{day:02d}.txt").read_text().strip()


class Cell:
    def __init__(self):
        self.parent_i = 0
        self.parent_j = 0
        self.f = float("inf")
        self.g = float("inf")
        self.h = 0


def is_blocked(grid, row, col):
    return grid[row][col] == "#"


def is_destination(row, col, dest):
    return row == dest[0] and col == dest[1]


def h_value(row, col, dest):
    return abs(row - dest[0]) + abs(col - dest[1])


def trace_back(cell_details, dest):
    path = []
    row, col = dest
    while not (
        cell_details[row][col].parent_i == row
        and cell_details[row][col].parent_j == col
    ):
        path.append((row, col))
        row, col = (
            cell_details[row][col].parent_i,
            cell_details[row][col].parent_j,
        )
    path.append((row, col))
    path.reverse()
    return path


def a_star_search(grid, src, dest, ROW, COL):
    closed_list = [[False for _ in range(COL)] for _ in range(ROW)]
    cell_details = [[Cell() for _ in range(COL)] for _ in range(ROW)]

    i, j = src

    cell_details[i][j].f = 0
    cell_details[i][j].g = 0
    cell_details[i][j].h = 0
    cell_details[i][j].parent_i = i
    cell_details[i][j].parent_j = j

    open_list = []
    heapq.heappush(open_list, (0.0, i, j))

    directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]

    while open_list:
        _, i, j = heapq.heappop(open_list)

        if closed_list[i][j]:
            continue

        closed_list[i][j] = True

        if is_destination(i, j, dest):
            return trace_back(cell_details, dest)

        for di, dj in directions:
            new_i = i + di
            new_j = j + dj

            if not (0 <= new_i < ROW and 0 <= new_j < COL):
                continue
            if is_blocked(grid, new_i, new_j):
                continue
            if closed_list[new_i][new_j]:
                continue

            g_new = cell_details[i][j].g + 1.0
            h_new = h_value(new_i, new_j, dest)
            f_new = g_new + h_new

            if cell_details[new_i][new_j].f > f_new:
                cell_details[new_i][new_j].f = f_new
                cell_details[new_i][new_j].g = g_new
                cell_details[new_i][new_j].h = h_new

                cell_details[new_i][new_j].parent_i = i
                cell_details[new_i][new_j].parent_j = j

                heapq.heappush(open_list, (f_new, new_i, new_j))

    return None


grids = [region.splitlines() for region in data.split("\n\n")]

path_length_per_grid = []

for grid in grids:
    total_steps = []
    src_pos = []
    n = len(grid[0])
    for col in range(n):
        if grid[1][col] == "@":
            src_pos.append([1, col])
    dest_pos = []
    for col in range(n):
        if grid[-2][col] == "S":
            dest_pos.append([len(grid) - 2, col])

    for src, dest in zip(src_pos, dest_pos):
        path = a_star_search(grid, src, dest, len(grid), len(grid[0]))
        total_steps.append(len(path) - 1)
    path_length_per_grid.append(sum(total_steps))

out = 1
for p in path_length_per_grid:
    out *= p

print(out)


# part 2
def solve_broadcast(grid):
    rows, cols = len(grid), len(grid[0])
    directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
    INF = float("inf")

    def idx(r, c):
        return r * cols + c

    # step[d][cell] = cell after instruction d (stay put if blocked)
    step = [[0] * (rows * cols) for _ in directions]
    neighbours = [[] for _ in range(rows * cols)]
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "#":
                continue
            for d, (dr, dc) in enumerate(directions):
                nr, nc = r + dr, c + dc
                if grid[nr][nc] != "#":
                    step[d][idx(r, c)] = idx(nr, nc)
                    neighbours[idx(r, c)].append(idx(nr, nc))
                else:
                    step[d][idx(r, c)] = idx(r, c)

    start = tuple(
        idx(r, c) for r in range(rows) for c in range(cols) if grid[r][c] == "@"
    )
    shelters = frozenset(
        idx(r, c) for r in range(rows) for c in range(cols) if grid[r][c] == "S"
    )

    # distance from each cell to the nearest shelter (multi-source BFS)
    dist = [INF] * (rows * cols)
    q = deque(shelters)
    for s in shelters:
        dist[s] = 0
    while q:
        cur = q.popleft()
        for n in neighbours[cur]:
            if dist[n] == INF:
                dist[n] = dist[cur] + 1
                q.append(n)

    def h(state):
        return max(dist[p] for p in state)

    best = {start: 0}
    heap = [(h(start), 0, start)]
    while heap:
        _, g, state = heapq.heappop(heap)
        if g > best.get(state, INF):
            continue
        if all(p in shelters for p in state):
            return g
        for d in range(4):
            s = step[d]
            nxt = tuple(s[p] for p in state)
            ng = g + 1
            if ng < best.get(nxt, INF):
                best[nxt] = ng
                heapq.heappush(heap, (ng + h(nxt), ng, nxt))
    return None


results = [solve_broadcast(g) for g in grids]

out = 1
for r in results:
    out *= r
print(out)
