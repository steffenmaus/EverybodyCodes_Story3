with open('input2.txt') as file:
    lines = [line.rstrip() for line in file]


def match(a, b):
    ca, sa = a.split(" ")
    cb, sb = b.split(" ")
    if ca == cb or sa == sb:
        return True
    return False


def add(at, new):
    if nodes[at][3] is not None:
        res = add(nodes[at][3], new)
        if res:
            return True
    elif match(nodes[at][1], new[1]):
        nodes[at][3] = new[0]
        return True

    if nodes[at][4] is not None:
        res = add(nodes[at][4], new)
        if res:
            return True
    elif match(nodes[at][2], new[1]):
        nodes[at][4] = new[0]
        return True

    return False


def read(at):
    if nodes[at][3] is not None:
        read(nodes[at][3])
    READ.append(at)
    if nodes[at][4] is not None:
        read(nodes[at][4])


nodes = {}
root = None

for l in lines:
    id, plug, ls, rs, _ = [x.split("=")[1] for x in l.split(",")]
    nodes[id] = [plug, ls, rs, None, None]

    if root is None:
        root = id
    else:
        r = add(root, (id, plug))

READ = []
read(root)
total = 0
for a, b in enumerate(READ, 1):
    total += int(a) * int(b)
print(total)
