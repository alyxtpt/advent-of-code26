# 05/12/26
from pathlib import Path

day = 5
data = Path(f"inputs/day{day:02d}.txt").read_text().split()


def apply_button(value, button):
    if "*" in button:
        return value * int(button[2])
    if "/" in button:
        return value // int(button[2])
    if "-" in button:
        return int(str(value).replace(button[1], button[4]))
    if "b" in button:
        if len(str(value)) == 1:
            return 0
        return int(str(value)[:-1])
    if "o" in button:
        return int(str(oct(value))[2:])

    return int(str(value) + button[1])


queue = [(0, 0)]
visited = [0]

while queue:
    value, depth = queue[0]
    queue = queue[1:]

    # if depth == 3:  (for p1)
    #    continue

    for button in data:
        new_value = apply_button(value, button)

        if new_value not in visited and new_value <= 9999:  # '<= 9999' for p2
            queue.append((new_value, depth + 1))
            visited.append(new_value)

print(sum(visited))
