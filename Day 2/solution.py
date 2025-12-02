with open("Day 2/data.txt", "r") as f:
    data = f.read().split(",")

part_1_list_to_work_on = []
part_2_list_to_work_on = []

part_1_all_possible = []
part_2_all_possible = []

total_part_1 = 0

print(data)


for line in data:
    a, b = line.strip().split("-")
    print(f"Processing pair: a={a} and b={b}")
    if (
        (len(a) % 2 == 0 and len(b) % 2 == 0)
        or (len(a) % 2 == 0 and len(b) % 2 == 1)
        or (len(a) % 2 == 1 and len(b) % 2 == 0)
    ):
        part_1_list_to_work_on.append((int(a), int(b)))
    part_2_list_to_work_on.append((int(a), int(b)))


print("Final list to work on:", part_1_list_to_work_on)


for a, b in part_1_list_to_work_on:
    # print all numbers from a to b inclusive
    for i in range(a, b + 1):
        print(i)
        part_1_all_possible.append(i)

for num in part_1_all_possible:
    length = len(str(num)) / 2
    first_half = str(num)[: int(length)]
    second_half = str(num)[int(length) :]
    if first_half == second_half:
        total_part_1 += num
        print(f"Found invalid: {num}")

print(f"Total invalid sum part 1: {total_part_1}")


# part 2 now break each digit into x equal parts and check if all the parts are the same
total_part_2 = 0

for a, b in part_2_list_to_work_on:
    for i in range(a, b + 1):
        part_2_all_possible.append(i)

for num in part_2_all_possible:
    str_num = str(num)
    length = len(str_num)
    found_invalid = False

    for part_size in range(1, length // 2 + 1):
        if length % part_size == 0:
            parts = [
                str_num[i : i + part_size] for i in range(0, length, part_size)
            ]
            if all(part == parts[0] for part in parts):
                total_part_2 += num
                found_invalid = True
                print(f"Found invalid: {num} with part size {part_size}")
                break
    if not found_invalid:
        print(f"Valid number: {num}")
print(f"Total invalid sum part 2: {total_part_2}")

