with open("day04.txt") as f:
    input_ = f.read()


puzzle = [list(line) for line in input_.splitlines()]
height = len(puzzle)
width = len(puzzle[0])

deltas = [
    (-1, -1),
    (-1, 0),
    (-1, 1),
    (0, -1),
    (0, 1),
    (1, -1),
    (1, 0),
    (1, 1),
]

acc = 0
for y0, line in enumerate(puzzle):
    for x0, char in enumerate(line):
        if char == "@":
            adjacent = 0
            for dy, dx in deltas:
                y1 = y0 + dy
                x1 = x0 + dx
                if y1 < 0 or y1 >= height or x1 < 0 or x1 >= width:
                    continue
                if puzzle[y1][x1] == "@":
                    adjacent += 1
            if adjacent < 4:
                acc += 1

print("part1: ", acc)

acc = 0
while True:
    queue = []
    for y0, line in enumerate(puzzle):
        for x0, char in enumerate(line):
            if char == "@":
                adjacent = 0
                for dy, dx in deltas:
                    y1 = y0 + dy
                    x1 = x0 + dx
                    if y1 < 0 or y1 >= height or x1 < 0 or x1 >= width:
                        continue
                    if puzzle[y1][x1] == "@":
                        adjacent += 1
                if adjacent < 4:
                    queue.append((y0, x0))
    if len(queue) == 0:
        break
    acc += len(queue)
    for y, x in queue:
        puzzle[y][x] = "."

print("part2: ", acc)
