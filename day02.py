with open("day02.txt") as f:
    puzzle = f.read()


def digits(n):
    if n == 0:
        return [0]
    digits = []
    while n > 0:
        digits.append(n % 10)
        n //= 10
    digits.reverse()
    return digits


acc = 0
for x in puzzle.split(","):
    [first, last] = x.split("-")
    for y in range(int(first), int(last) + 1):
        d = digits(y)
        if len(d) % 2 > 0:
            continue
        a = d[: len(d) // 2]
        b = d[len(d) // 2 :]
        if a == b:
            acc += y

print("part1: ", acc)

acc = 0
visited = set()
for x in puzzle.split(","):
    [first, last] = x.split("-")
    for y in range(int(first), int(last) + 1):
        d = digits(y)
        for l in range(1, len(d) // 2 + 1):
            m = l
            a = d[:l]
            found = True
            while m < len(d):
                b = d[m : m + l]
                if a != b:
                    found = False
                    break
                m += l
            if found:
                if y not in visited:
                    acc += y
                visited.add(y)

print("part2: ", acc)
