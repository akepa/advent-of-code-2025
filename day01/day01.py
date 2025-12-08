if __name__ == '__main__':

    pointer = 50
    password = 0

    with open("input2.txt") as fp:
        lines = [l.strip() for l in fp if l.strip()]

    for line in lines:
        direction = line[0]
        distance = int(line[1:])

        if direction == "R":
            pointer = (pointer + distance) % 100
        else:
            pointer = (pointer - distance) % 100

        if pointer == 0:
            password += 1

    print(f"Password: {password}")
