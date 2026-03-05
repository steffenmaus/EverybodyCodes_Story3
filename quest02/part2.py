with open('input2.txt') as file:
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
target = None

for y in range(Y):
    for x in range(X):
        p = (x, y)
        match lines[y][x]:
            case "#":
                target = p
            case "@":
                start = p

dirs = [(0, -1), (1, 0), (0, 1), (-1, 0)]
dir = 0

neigh = get_all_nei(target)

DONE = set()
DONE.add(target)
steps = 0
current = start
while not all([n in DONE for n in neigh]):
    DONE.add(current)

    for n in get_all_nei(current):
        res = check_surround(n)
        if res:
            DONE |= res

    dx, dy = dirs[dir]
    next = current[0] + dx, current[1] + dy
    if next not in DONE:
        current = next
        steps += 1
    dir += 1
    dir %= 4

print(steps)
