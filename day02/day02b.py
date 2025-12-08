def find_divisors(length):
    divisors = []
    for i in range(2, length+1):
        if length % i == 0:
            divisors.append(i)

    return divisors


def find_chunks(num_str, d):
    length = len(num_str)
    step = length // d
    chunks = []
    for i in range(0, length, step):
        chunk = num_str[i:i+step]
        chunks.append(chunk)
    return chunks

def is_invalid(num):
    num_str = str(num)
    length = len(num_str)
    divisors = find_divisors(length)
    for d in divisors:
        chunks = find_chunks(num_str, d)
        if len(set(chunks)) == 1:
            return True
    return False



if __name__ == '__main__':

    with open("input2.txt") as fp:
        ranges = fp.readline().strip().split(",")

    invalid_ids = []

    for r in ranges:
        low, high = r.split("-")

        std_low = int(low)
        std_high = int(high)

        for num in range(std_low, std_high+1):
            if is_invalid(num):
                invalid_ids.append(num)

    print(f"Invalid ids: {invalid_ids}")
    print(f"Result: {sum(invalid_ids)}")

