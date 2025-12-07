with open('day01.txt') as f:
    lines = f.readlines()

dial = 50
zeroes = 0
for line in lines:
    direction = line[0]
    amount = int(line[1:].strip())
    if direction == 'L':
        amount = -amount
    dial += amount
    dial %= 100
    if dial == 0:
        zeroes += 1

print('zeroes: ', zeroes)

dial = 50
crossings = 0
for line in lines:
    direction = line[0]
    amount = int(line[1:].strip())
    delta = 1
    if direction == 'L':
        delta = -1
    for _ in range(amount):
        dial += delta
        dial %= 100
        if dial == 0:
            crossings += 1

print('crossings: ', crossings)
