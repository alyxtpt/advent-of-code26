# 11/12/26
from pathlib import Path

day = 11
data = Path(f"inputs/day{day:02d}.txt").read_text().strip().split("\n")


def change_result(line, result):
    splitted = line.split(" ")
    if splitted[2] == "acc":
        return result + int(splitted[4])
    else:
        return int(splitted[2]) - result


out = 2026

for line in data:
    if "if" in line:
        check = line[line.index("f") + 8 :]
        if "<" in line and out < int(check) or ">" in line and out > int(check):
            out = change_result(line, out)
    else:
        out = change_result(line, out)


print(out)
