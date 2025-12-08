def format_range(line):
    a, b = line.split("-")
    a = int(a)
    b = int(b)
    if a < b:
        return (a, b)
    return (b, a)

if __name__ == '__main__':

    with open("input2.txt") as fp:
        lines = [l.strip() for l in fp if l.strip()]

    ranges = [format_range(l) for l in lines if "-" in l]
    ingredients = [int(l) for l in lines if "-" not in l]

    num_fresh = 0

    for ingredient in ingredients:
        for lower, upper in ranges:
            if lower <= ingredient <= upper:
                num_fresh += 1
                break

    print(f"Num fresh: {num_fresh}")