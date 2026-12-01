# 01/12/26

counter = {}
with open("01.txt", "r") as fp:
    for line in fp:
        if line in counter:
            counter[line] += 1
        else:
            counter[line] = 0

x = list(counter.items())


def func(e):
    return e[1]


x.sort(reverse=False, key=func)  # True for p1, False for p2

print(int(x[0][0]) * int(x[1][0]) * int(x[2][0]))
