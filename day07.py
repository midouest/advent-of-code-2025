from collections import defaultdict

with open("day07.txt") as f:
    input_ = f.read()


puzzle = input_.splitlines()

height = len(puzzle)
width = len(puzzle[0])
start = width // 2

beams = {
    (1, start): 1,
}
splits = 0
paths = 0
while beams:
    new_beams = defaultdict(int)
    for (y0, x0), n in beams.items():
        y1 = y0 + 1
        if y1 >= height or x0 < 0 or x0 >= width:
            paths += n
            continue
        if puzzle[y1][x0] == "^":
            new_beams[(y1, x0 - 1)] += n
            new_beams[(y1, x0 + 1)] += n
            splits += 1
        else:
            new_beams[(y1, x0)] += n
    beams = new_beams


print("part1: ", splits)
print("part2: ", paths)
