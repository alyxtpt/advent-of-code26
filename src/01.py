# 01/12/26
from pathlib import Path

day = 1
data = Path(f"inputs/day{day:02d}.txt").read_text()
lines = data.splitlines()

counter = {}

for line in lines:
    if line in counter:
        counter[line] += 1
    else:
        counter[line] = 0

x = list(counter.items())


def func(e):
    return e[1]


x.sort(reverse=False, key=func)  # True for p1, False for p2

print(int(x[0][0]) * int(x[1][0]) * int(x[2][0]))
