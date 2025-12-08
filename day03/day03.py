def compute_joltage(line):
    length = len(line)

    max_fst = -1
    max_idx = -1

    for i in range(0, length-1):
        num = int(line[i])

        if num > max_fst:
            max_fst = num
            max_idx = i

        if max_fst == 9:
            break

    max_snd = -1
    for i in range(max_idx+1, length):
        num = int(line[i])

        if num > max_snd:
            max_snd = num

    return max_fst*10+max_snd

if __name__ == '__main__':

    with open("input2.txt") as fp:
        lines = [l.strip() for l in fp if l.strip()]

    numbers = []
    for line in lines:
        numbers.append(compute_joltage(line))

    print(f"Numbers: {numbers}")
    print(f"Result: {sum(numbers)}")