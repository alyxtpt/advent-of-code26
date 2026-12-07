# 07/12/26
import re
from pathlib import Path

import numpy as np

day = 7
data = Path(f"inputs/day{day:02d}.txt").read_text().strip().split("\n")


def find_between(arr):
    a = arr[0]
    b = arr[1]
    x = (a[0] + b[0]) / 2
    y = (a[1] + b[1]) / 2
    return (x, y)


relevant = {}
instructions = []
nodes = set()

for string in data:
    match = re.fullmatch(r"(\w+) is at (-?\d+),(-?\d+)", string)
    if match:
        node, x, y = match.groups()
        instructions.append(("at", node, int(x), int(y)))
        nodes.add(node)
        continue

    match = re.fullmatch(r"(\w+) is ([+-]?\d+),([+-]?\d+) from (\w+)", string)
    if match:
        node, x, y, reference = match.groups()
        instructions.append(("from", node, int(x), int(y), reference))
        nodes.update([node, reference])
        continue

    match = re.fullmatch(r"(\w+) is between (\w+) and (\w+)", string)
    if match:
        node, node1, node2 = match.groups()
        instructions.append(("between", node, node1, node2))
        nodes.update([node, node1, node2])


nodes = sorted(nodes)
indices = {node: i for i, node in enumerate(nodes)}

A = []
bx = []
by = []

for instruction in instructions:
    kind = instruction[0]
    row = np.zeros(len(nodes))

    if kind == "at":
        _, node, x, y = instruction
        row[indices[node]] = 1
        A.append(row)
        bx.append(x)
        by.append(y)

    elif kind == "from":
        _, node, x, y, reference = instruction
        row[indices[node]] = 1
        row[indices[reference]] = -1
        A.append(row)
        bx.append(x)
        by.append(y)

    elif kind == "between":
        _, node, node1, node2 = instruction
        row[indices[node]] = 2
        row[indices[node1]] = -1
        row[indices[node2]] = -1
        A.append(row)
        bx.append(0)
        by.append(0)

A = np.array(A)
bx = np.array(bx)
by = np.array(by)

x, *_ = np.linalg.lstsq(A, bx, rcond=None)
y, *_ = np.linalg.lstsq(A, by, rcond=None)


def get_coordinates(node):
    i = indices[node]
    return (round(x[i]), round(y[i]))


print(get_coordinates("SHOVEL"))
print(get_coordinates("X"))
