with open('input3.txt') as file:
    lines = [line.rstrip() for line in file]


def strong_match(a, b):
    return a == b


def weak_match(a, b):
    ca, sa = a.split(" ")
    cb, sb = b.split(" ")
    if a != b and (ca == cb or sa == sb):
        return True
    return False


def match(a, b):
    return strong_match(a, b) or weak_match(a, b)


def add(at, new):
    left_shape = nodes[at][1]
    right_shape = nodes[at][2]
    left_id = nodes[at][3]
    right_id = nodes[at][4]
    if left_id is not None:
        if strong_match(left_shape, new[1]) and weak_match(left_shape, nodes[left_id][0]):
            nodes[at][3] = new[0]
            new = (left_id, nodes[left_id][0])
        else:
            res = add(left_id, new)
            if res is None:
                return None
            else:
                new = res
    elif match(left_shape, new[1]):
        nodes[at][3] = new[0]
        return None

    if right_id is not None:
        if strong_match(right_shape, new[1]) and weak_match(right_shape, nodes[right_id][0]):
            nodes[at][4] = new[0]
            new = (right_id, nodes[right_id][0])
        else:
            res = add(right_id, new)
            if res is None:
                return None
            else:
                new = res
    elif match(right_shape, new[1]):
        nodes[at][4] = new[0]
        return None

    if at == root:
        return add(at, new)

    return new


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
