# 09/12/26
from pathlib import Path

day = 9
data = Path(f"inputs/day{day:02d}.txt").read_text().strip().splitlines()
grid = [list(line) for line in data]

connections = {
    "|": {"U", "D"},
    "-": {"L", "R"},
    "F": {"D", "R"},
    "7": {"D", "L"},
    "L": {"U", "R"},
    "J": {"U", "L"},
}

opposite = {
    "U": "D",
    "D": "U",
    "L": "R",
    "R": "L",
}

# Direction -> coordinate change
directions = {
    "U": (-1, 0),
    "D": (1, 0),
    "L": (0, -1),
    "R": (0, 1),
}

height = len(grid)
width = len(grid[0])


def get_possible_shapes(grid, i, j):
    possible = set(connections.keys())

    for direction, (di, dj) in directions.items():
        ni = i + di
        nj = j + dj

        if not (0 <= ni < height and 0 <= nj < width):
            possible = {
                shape for shape in possible if direction not in connections[shape]
            }
            continue

        neighbor = grid[ni][nj]

        if neighbor == "#":
            possible = {
                shape for shape in possible if direction not in connections[shape]
            }

        elif neighbor in connections:
            if opposite[direction] in connections[neighbor]:
                possible = {
                    shape for shape in possible if direction in connections[shape]
                }
            else:
                possible = {
                    shape for shape in possible if direction not in connections[shape]
                }

    return possible


def deduce(grid):

    changed = True

    while changed:
        changed = False

        updates = []

        for i in range(height):
            for j in range(width):
                if grid[i][j] != ".":
                    continue

                possible = get_possible_shapes(grid, i, j)

                if len(possible) == 1:
                    shape = next(iter(possible))
                    updates.append((i, j, shape))

        for i, j, shape in updates:
            grid[i][j] = shape
            changed = True

    return grid


def calculate_print_time(grid):
    base_times = {
        "|": 2,
        "-": 3,
        "F": 5,
        "7": 7,
        "L": 11,
        "J": 13,
    }

    total = 0

    for i in range(height):
        for j in range(width):
            tile = grid[i][j]

            if tile in base_times:
                position_factor = 1 + i + 1000 * j
                total += base_times[tile] * position_factor

    return total


deduce(grid)

print("Print time:", calculate_print_time(grid))
