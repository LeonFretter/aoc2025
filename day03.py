def find_largest_index(line: str) -> int:
    largest_idx = -1
    for i in range(len(line)):
        if largest_idx == -1 or int(line[i]) > int(line[largest_idx]):
            largest_idx = i
    return largest_idx

def find_smallest_index(line: str) -> int:
    smallest_idx = -1
    for i in range(len(line)):
        if smallest_idx == -1 or int(line[i]) < int(line[smallest_idx]):
            smallest_idx = i
    return smallest_idx

def compute_joltage(line: str) -> int:
    # not last index (string ends with null so -2 instead of -1)
    rest = line[:-1]
    first_idx = find_largest_index(rest)
    rest = line[first_idx + 1:]
    second_idx = find_largest_index(rest)
    second_idx += first_idx + 1
    return int(line[first_idx] + line[second_idx])

def compute_total_joltage(lines: list[str]) -> int:
    total = 0
    for line in lines:
        total += compute_joltage(line)
    return total

def second_joltage_step(line: str) -> str:
    for i in range(0, len(line)):
        max_remove = len(line) - 11
        subline = line[i:i + max_remove + 1]
        largest_idx_subline = find_largest_index(subline)
        if largest_idx_subline > 0:
            # remove elements from i until largest_idx_subline
            line_prev = line[:i]
            line_after = line[i + largest_idx_subline:]
            line = line_prev + line_after
            return line
    
    # nothing found to remove, remove smallest element
    smallest_idx = find_smallest_index(line)
    return line[:smallest_idx] + line[smallest_idx + 1:]

def compute_second_joltage(line: str) -> int:
    # 12 digits => after max digit must be at least 11 digits
    max_idx = find_largest_index(line[:-11])
    rest_line = line[max_idx + 1:]
    # problem: leftmost elements should be as large as possible
    # so if on right persists larger element, remove element(s) on left
    while len(rest_line) > 11:
        rest_line = second_joltage_step(rest_line)
   
    return int(line[max_idx] + rest_line)

def compute_total_second_joltage(lines: list[str]) -> int:
    total = 0
    for line in lines:
        total += compute_second_joltage(line)
    return total

if __name__ == "__main__":
    test_lines = ["987654321111111","811111111111119","234234234234278","818181911112111"]
    test_results = [compute_joltage(line) for line in test_lines]
    assert test_results == [98, 89, 78, 92]
    test_res = compute_total_joltage(test_lines) 
    assert test_res == 357

    with open("03.txt", "r") as f:
        lines = [line.strip() for line in f.readlines()]
    total_joltage = compute_total_joltage(lines)
    print(f"Total joltage: {total_joltage}")

    test_results_second = [compute_second_joltage(line) for line in test_lines]
    assert test_results_second == [987654321111, 811111111119,434234234278, 888911112111]
    test_res_second = compute_total_second_joltage(test_lines) 
    assert test_res_second == 3121910778619

    with open("03.txt", "r") as f:
        lines = [line.strip() for line in f.readlines()]
    total_second_joltage = compute_total_second_joltage(lines)
    print(f"Total second joltage: {total_second_joltage}")