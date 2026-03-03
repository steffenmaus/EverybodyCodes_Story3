with open('input1.txt') as file:
    lines = [line.rstrip() for line in file]


def parse(s):
    n = 0
    for c in s:
        n *= 2
        if c.isupper():
            n += 1
    return n


total = 0

for l in lines:
    n, colors = l.split(":")
    r, g, b = list(map(parse, colors.split(" ")))

    if g > b and g > r:
        total += int(n)

print(total)
