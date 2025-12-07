with open("day05.txt") as f:
    input_ = f.read()


a, b = input_.split("\n\n")
fresh = []
for line in a.splitlines():
    left, right = line.split("-")
    fresh.append((int(left), int(right)))
available = [int(x) for x in b.splitlines()]

acc = 0
for ingredient in available:
    for lower, upper in fresh:
        if ingredient >= lower and ingredient <= upper:
            acc += 1
            break

print("part1: ", acc)

fresh.sort()
merged = [fresh[0]]
for lf, uf in fresh[1:]:
    lm, um = merged[-1]
    if lf <= um:
        merged[-1] = (lm, max(uf, um))
    else:
        merged.append((lf, uf))

acc = 0
for l, u in merged:
    acc += u - l + 1

print("part2: ", acc)
