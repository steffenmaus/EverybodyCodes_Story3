from collections import defaultdict

with open('input2.txt') as file:
    lines = [line.rstrip() for line in file]


def parse(s):
    n = 0
    for c in s:
        n *= 2
        if c.isupper():
            n += 1
    return n


shines = defaultdict(list)

for l in lines:
    n, colors = l.split(":")
    r, g, b, s = list(map(parse, colors.split(" ")))

    shines[s].append((r + g + b, n))

print(sorted(shines[max(shines)])[0][1])
