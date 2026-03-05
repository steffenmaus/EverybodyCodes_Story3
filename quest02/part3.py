with open('input3.txt') as file:
    lines = [line.rstrip() for line in file]


def get_all_nei(p):
    x, y = p
    r = [(x, y + 1), (x, y - 1), (x + 1, y), (x - 1, y)]
    return r


def check_surround(p):
    open = set()
    completed = set()
    open.add(p)
    TTL = 200
    while open:
        TTL -= 1
        if TTL == 0:
            return None
        current = open.pop()
        completed.add(current)
        for n in get_all_nei(current):
            if n not in DONE and n not in completed:
                open.add(n)
    return completed


X = len(lines[0])
Y = len(lines)

start = None
targets = set()

for y in range(Y):
    for x in range(X):
        p = (x, y)
        match lines[y][x]:
            case "#":
                targets.add(p)
            case "@":
                start = p

neigh = set()
for t in targets:
    neigh |= set(get_all_nei(t))

DONE = set()
DONE |= targets
DONE.add(start)

for t in targets:
    for n in get_all_nei(t):
        res = check_surround(n)
        if res:
            DONE |= res

steps = 0
dirs = [(0, -1), (0, -1), (0, -1), (1, 0), (1, 0), (1, 0), (0, 1), (0, 1), (0, 1), (-1, 0), (-1, 0), (-1, 0)]
dir = 0
current = start
while not all([n in DONE for n in neigh]):

    dx, dy = dirs[dir]
    next = (current[0] + dx, current[1] + dy)
    if next not in DONE:
        current = next
        DONE.add(current)
        steps += 1
        for n in get_all_nei(current):
            res = check_surround(n)
            if res:
                DONE |= res
    dir += 1
    dir %= 12

print(steps)
