import operator

with open("day06.txt") as f:
    input_ = f.read()

lines = input_.splitlines()
nums = [[int(x) for x in line.split()] for line in lines[:-1]]
ops = lines[-1].split()

width = len(nums[0])
height = len(nums)
total = 0
for x in range(width):
    if ops[x] == "*":
        op = operator.mul
    else:
        op = operator.add

    acc = nums[0][x]
    for y in range(1, height):
        acc = op(acc, nums[y][x])
    total += acc

print("part1: ", total)


def undigits(ds: list[int]):
    acc = 0
    for d in ds:
        acc = acc * 10 + d
    return acc


x = len(lines[0]) - 1
total = 0
digits = []
while x >= 0:
    num: list[int] = []
    for y, line in enumerate(lines[:-1]):
        z = line[x]
        if z != " ":
            num.append(int(z))

    digits.append(num)

    z = lines[-1][x]
    if z != " ":
        if z == "*":
            op = operator.mul
        else:
            op = operator.add
        acc = undigits(digits[0])
        for num in digits[1:]:
            n = undigits(num)
            acc = op(acc, n)
        total += acc
        digits = []
        x -= 2
    else:
        x -= 1

print("part2: ", total)
