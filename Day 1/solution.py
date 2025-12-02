def split_input(inp):
    op = "plus" if inp.startswith("R") else "minus"
    num = int(inp[1:].strip())
    return op, num


def hits_during_move(start, distance, operation):
    if operation == "plus":
        k0 = (-start) % 100
    else:
        k0 = start % 100

    if k0 == 0:
        k0 = 100

    if distance < k0:
        return 0
    return 1 + (distance - k0) // 100


with open("Day 1/data.txt", "r") as f:
    lines = [l.strip() for l in f.read().splitlines() if l.strip()]

starting_point = 50
pos = starting_point

positions = []
part1_count = 0
part2_count = 0

for line in lines:
    operation, number = split_input(line)
    part2_count += hits_during_move(pos, number, operation)
    if operation == "plus":
        pos = (pos + number) % 100
    else:
        pos = (pos - number) % 100

    positions.append(pos)
    if pos == 0:
        part1_count += 1

print("All end positions:", positions)
print("Part 1 - number of 0 positions (end of rotations):", part1_count)
print("Part 2 - number of times dial points at 0 (during rotations):", part2_count)
