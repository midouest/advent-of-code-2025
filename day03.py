with open("day03.txt") as f:
    input_ = f.read()


puzzle = [[int(x) for x in line] for line in input_.splitlines()]


def undigits(ds):
    acc = 0
    for d in ds:
        acc = acc * 10 + d
    return acc


acc = 0
for line in puzzle:
    left = 0
    right = 0
    for i in range(len(line) - 1):
        j = i + 1
        a = line[i]
        b = line[j]
        if a > left:
            left = a
            right = b
        elif b > right:
            right = b
    joltage = undigits([left, right])
    acc += joltage

print("part1: ", acc)

acc = 0
for line in puzzle:
    batteries = line[:12]
    for i in range(len(line) - 11):
        shift = False
        for j in range(12):
            x = line[i + j]
            if x > batteries[j] or shift:
                batteries[j] = x
                shift = True

    joltage = undigits(batteries)
    acc += joltage

print("part2: ", acc)
