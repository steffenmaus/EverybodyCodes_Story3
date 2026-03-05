with open('input1.txt') as file:
    lines = [line.rstrip() for line in file]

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

known = set()
dirs = [(0, -1), (1, 0), (0, 1), (-1, 0)]
dir = 0
current = start
while current != target:
    known.add(current)
    dx, dy = dirs[dir]
    next = current[0] + dx, current[1] + dy
    if next not in known:
        current = next

    dir += 1
    dir %= 4

print(len(known))
