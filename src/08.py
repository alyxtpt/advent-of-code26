# 08/12/26
from math import isqrt
from pathlib import Path

day = 8
data = Path(f"inputs/day{day:02d}.txt").read_text().strip().split()

p2 = True

seed = data[1]
additional = 100_000_000_000_000
start = int(data[4])
length = int(data[7])
L = len(seed)
counter = 0


def get_char(pos):
    while pos > L:
        n = (isqrt(1 + 8 * (pos - L)) - 1) // 2

        if n * (n + 1) // 2 < pos - L:
            n += 1

        offset = pos - L - n * (n - 1) // 2

        pos = 2 * n - offset
    return seed[pos - 1]


if p2:
    start += additional
    password = "".join(get_char(pos) for pos in range(start, start + length))
    print(password)
else:
    while len(seed) < start + length - 1:
        add = seed[counter : counter + counter + 1]
        seed += add[::-1]
        counter += 1
    print(seed[start - 1 : start - 1 + length])
