# 04/12/26
from pathlib import Path

day = 4
data = Path(f"inputs/day{day:02d}.txt").read_text().splitlines()


def min_instructions(line):
    n = len(line)
    for p in range(1, n + 1):
        residue_map = {}
        valid = True
        for i, ch in enumerate(line):
            if ch == "?":
                continue
            r = i % p
            if r in residue_map:
                if residue_map[r] != ch:
                    valid = False
                    break
            else:
                residue_map[r] = ch
        if valid:
            return p
    return n


count = 0
for line in data:
    line = line.strip()
    count += min_instructions(line)

print(count)

giant = "".join(data)

print(min_instructions(giant))
