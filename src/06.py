# 06/12/26
import re
from pathlib import Path

day = 6
data = Path(f"inputs/day{day:02d}.txt").read_text().split()


def create_adjecency_matrix(data):
    catalog = {}
    counter = 0
    for i in range(len(data)):
        ids = re.split(r"[-,]", data[i])
        for id in ids:
            if id not in catalog:
                catalog[id] = counter
                counter += 1

    adjecency_matrix = [
        [0 for col in range(len(catalog))] for row in range(len(catalog))
    ]

    for i in range(len(data)):
        ids = re.split(r"[-,]", data[i])
        row = catalog[ids[0]]
        adjecent = ids[1:]
        for id in adjecent:
            neighbour = catalog[id]
            adjecency_matrix[row][neighbour] = 1
            adjecency_matrix[neighbour][row] = 1

    return adjecency_matrix, catalog


def find_middle(adjecency_matrix, catalog):

    n = len(adjecency_matrix)
    active = set(range(n))

    while len(active) > 1:
        to_remove = []

        for row in active:
            degree = sum(adjecency_matrix[row])
            if degree <= 3 and degree > 0:
                to_remove.append(row)

        if not to_remove:
            break

        for row in to_remove:
            active.remove(row)
            adjecency_matrix[row] = [0 for _ in range(n)]
            for i in range(n):
                adjecency_matrix[i][row] = 0

    keys = list(catalog.keys())
    return keys[active.pop()]


def create_graph(data):
    graph = {}

    for line in data:
        ids = re.split(r"[-,]", line.strip())

        source = ids[0]
        graph.setdefault(source, set())

        for target in ids[1:]:
            graph.setdefault(target, set())
            graph[source].add(target)
            graph[target].add(source)

    return graph


def bfs(graph, start):
    distances = {start: 0}
    queue = [start]

    while queue:
        current = queue[0]
        queue = queue[1:]

        for neighbour in graph[current]:
            if neighbour not in distances:
                distances[neighbour] = distances[current] + 1
                queue.append(neighbour)

    return distances


def transform(position, matrix):
    x, y = position

    return (matrix[0][0] * x + matrix[0][1] * y, matrix[1][0] * x + matrix[1][1] * y)


def find_coordinates(graph, adjecency_matrix):
    side = len(adjecency_matrix) ** 0.5

    corners = [vertex for vertex in graph if len(graph[vertex]) == 2]

    corner_distances = {corner: bfs(graph, corner) for corner in corners}

    # All possible rotations and reflections
    transforms = [
        ((1, 0), (0, 1)),
        ((-1, 0), (0, 1)),
        ((1, 0), (0, -1)),
        ((-1, 0), (0, -1)),
        ((0, 1), (1, 0)),
        ((0, -1), (1, 0)),
        ((0, 1), (-1, 0)),
        ((0, -1), (-1, 0)),
    ]

    anchors = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}

    # Find two corners on the same side
    for i in range(4):
        for j in range(i + 1, 4):
            a = corners[i]
            b = corners[j]

            da = corner_distances[a]
            db = corner_distances[b]

            if da[b] != side - 1:
                continue

            local = {}

            for vertex in graph:
                x = (da[vertex] - db[vertex] + side - 1) // 2
                y = da[vertex] - x

                local[vertex] = (x, y)

            # Try all possible orientations
            for matrix in transforms:
                p1 = transform(local["1"], matrix)
                p2 = transform(local["2"], matrix)
                p3 = transform(local["3"], matrix)

                # Translation using light 1
                tx = anchors["1"][0] - p1[0]
                ty = anchors["1"][1] - p1[1]

                # Verify the other two anchors
                if (p2[0] + tx, p2[1] + ty) != anchors["2"] or (
                    p3[0] + tx,
                    p3[1] + ty,
                ) != anchors["3"]:
                    continue

                target = transform(local["2026"], matrix)

                result = (target[0] + tx, target[1] + ty)

                return result


adjecency_matrix, catalog = create_adjecency_matrix(data)
print(find_middle(adjecency_matrix, catalog))
graph = create_graph(data)
print(find_coordinates(graph, adjecency_matrix))
