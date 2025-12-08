from collections import deque

def format_range(line):
    a, b = line.split("-")
    a = int(a)
    b = int(b)
    if a < b:
        return (a, b)
    return (b, a)

def find_nonoverlapping_ranges(ranges):
    ranges = sorted(ranges, key=lambda x: (x[0], x[1]))

    q = deque()
    for r in ranges:
        q.append(r)

    merged = []

    while (len(q) > 0):
        a = q.popleft()

        if len(q) > 0:
            b = q.popleft()
        else:
            merged.append(a)
            break

        # Not overlapped
        if a[1] < b[0]:
            merged.append(a)
            q.appendleft(b)
            continue
        # Subrange
        if b[1] <= a[1]:
            q.appendleft(a)
            continue
        # Overlap
        q.appendleft((a[0], b[1]))
    return merged

if __name__ == '__main__':

    with open("input2.txt") as fp:
        lines = [l.strip() for l in fp if l.strip()]

    ranges = [format_range(l) for l in lines if "-" in l]
    ranges = find_nonoverlapping_ranges(ranges)
    print(ranges)

    num_fresh = 0
    for r in ranges:
        num_fresh += r[1] - r[0] + 1

    print(f"Num fresh: {num_fresh}")
