from collections import defaultdict

with open('input3.txt') as file:
    lines = [line.rstrip() for line in file]


def parse(s):
    n = 0
    for c in s:
        n *= 2
        if c.isupper():
            n += 1
    return n


group_sizes = defaultdict(int)
group_scores = defaultdict(int)

for l in lines:
    n, colors = l.split(":")
    r, g, b, s = list(map(parse, colors.split(" ")))

    color = None
    if r > g and r > b:
        color = "r"
    elif g > r and g > b:
        color = "g"
    elif b > r and b > g:
        color = "b"

    tone = None
    if s <= 30:
        tone = "matte"
    elif s >= 33:
        tone = "shiny"

    if color and tone:
        key = (color, tone)
        group_sizes[key] += 1
        group_scores[key] += int(n)

key = sorted(group_sizes.items(), key=lambda t: t[1])[-1][0]
print(group_scores[key])
