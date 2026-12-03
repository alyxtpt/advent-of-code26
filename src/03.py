# 03/12/26
from pathlib import Path

day = 3
data = Path(f"inputs/day{day:02d}.txt").read_text()
grid = [list(line) for line in data.splitlines()]

width = len(grid[0])
height = len(grid)


def squareCheck(row, column):
    squares = 0
    if row < height - 1 and column < width - 1:
        for i in range(column + 1, width):
            if grid[row][i] == "#":
                distance = i - column
                if row + distance > height - 1:
                    continue
                if (
                    grid[row + distance][column] == "#"
                    and grid[row + distance][i] == "#"
                ):
                    squares += 1
        if column > 0:
            for i in range(row + 1, height):
                for j in range(width):
                    if j == column:
                        continue
                    if grid[i][j] == "#":
                        dheight = i - row
                        dwidth = j - column
                        if i + abs(dwidth) > height - 1:
                            continue
                        if dwidth < 0:
                            if column + dheight > width - 1:
                                continue
                            dwidth = abs(dwidth)
                            if (
                                grid[row + dwidth][column + dheight] == "#"
                                and grid[i + dwidth][j + dheight] == "#"
                            ):
                                squares += 0.5
                        else:
                            if column - dheight < 0:
                                continue
                            if (
                                grid[row + dwidth][column - dheight] == "#"
                                and grid[i + dwidth][j - dheight] == "#"
                            ):
                                squares += 0.5

    return squares


count = 0

for i in range(height):
    for j in range(width):
        if grid[i][j] == "#":
            count += squareCheck(i, j)

print(count)
