def is_invalid(num):
    num_str = str(num)
    length = len(num_str)
    middle = length // 2
    if num_str[:middle] == num_str[middle:]:
        return True
    return False

def standartize_low(low):
    length = len(low)
    if length % 2 == 1:
        return int("1"+"0"*length)
    return int(low)

def standartize_high(high):
    length = len(high)
    if length % 2 == 1:
        return int("9"*(length-1))
    return int(high)

if __name__ == '__main__':

    with open("input2.txt") as fp:
        ranges = fp.readline().strip().split(",")

    invalid_ids = []

    for r in ranges:
        low, high = r.split("-")

        std_low = standartize_low(low)
        std_high = standartize_high(high)

        if std_low > std_high:
            continue

        for num in range(std_low, std_high+1):
            if is_invalid(num):
                invalid_ids.append(num)

    print(f"Invalid ids: {invalid_ids}")
    print(f"Result: {sum(invalid_ids)}")

