NUM_BATTERIES = 12

def compute_joltage(line):
    length = len(line)

    numbers = []

    start_idx = 0

    for battery_idx in range(NUM_BATTERIES):
        left_idx = max(start_idx, battery_idx)
        right_idx = length - (NUM_BATTERIES - battery_idx -1)

        max_num = -1
        max_idx = -1

        for i in range(left_idx, right_idx):
            num = int(line[i])
            if num > max_num:
                max_num = num
                max_idx = i
            if max_num == 9:
                break

        numbers.append(max_num)
        start_idx = max_idx + 1

    print(numbers)

    return int(''.join(map(str, numbers)))


if __name__ == '__main__':

    with open("input2.txt") as fp:
        lines = [l.strip() for l in fp if l.strip()]

    numbers = []
    for line in lines:
        numbers.append(compute_joltage(line))

    print(f"Numbers: {numbers}")
    print(f"Result: {sum(numbers)}")