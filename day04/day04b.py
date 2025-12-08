def is_left_occupied(r, c, lines):
    if c == 0:
        return False
    return lines[r][c-1] == "@"

def is_right_occupied(r, c, lines, max_cols):
    if c == max_cols-1:
        return False
    return lines[r][c+1] == "@"

def is_above_occupied(r, c, lines):
    if r == 0:
        return False
    return lines[r-1][c] == "@"

def is_below_occupied(r, c, lines, max_rows):
    if r == max_rows-1:
        return False
    return lines[r+1][c] == "@"

def is_left_above_occupied(r, c, lines):
    if c == 0 or r == 0:
        return False
    return lines[r-1][c-1] == "@"

def is_right_above_occupied(r, c, lines, max_cols):
    if c == max_cols-1 or r == 0:
        return False
    return lines[r-1][c+1] == "@"

def is_left_below_occupied(r, c, lines, max_rows):
    if c == 0 or r == max_rows-1:
        return False
    return lines[r+1][c-1] == "@"

def is_right_below_occupied(r, c, lines, max_rows, max_cols):
    if c == max_cols-1 or r == max_rows-1:
        return False
    return lines[r+1][c+1] == "@"

def is_accessible(r, c, lines, num_rows, num_cols):
    counter = 0
    counter += is_left_occupied(r, c, lines)
    counter += is_right_occupied(r, c, lines, num_cols)
    counter += is_above_occupied(r, c, lines)
    counter += is_below_occupied(r, c, lines, num_rows)
    counter += is_left_above_occupied(r, c, lines)
    counter += is_right_above_occupied(r, c, lines, num_cols)
    counter += is_left_below_occupied(r, c, lines, num_rows)
    counter += is_right_below_occupied(r, c, lines, num_rows, num_cols)
    return counter < 4

def remove_roll(line, idx):
    return line[:idx] + "." + line[idx + 1:]

if __name__ == '__main__':

    with open("input2.txt") as fp:
        lines = [l.strip() for l in fp if l.strip()]

    num_rows = len(lines)
    num_cols = len(lines[0])


    total_removed = 0
    num_removed_iter = 0
    do_check = True
    iteration_number = 0

    while do_check:
        for r in range(num_rows):
            for c in range(num_cols):
                if lines[r][c] == "@":
                    if is_accessible(r, c, lines, num_rows, num_cols):
                        lines[r] = remove_roll(lines[r], c)
                        num_removed_iter += 1

        total_removed += num_removed_iter
        if num_removed_iter == 0:
            do_check = False

        iteration_number += 1

        print(f"Iteration {iteration_number}: {num_removed_iter}")
        num_removed_iter = 0

    print(f"Total removed: {total_removed}")