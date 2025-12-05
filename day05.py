class Range:
    def __init__(self, start: int, end: int):
        self.start = start
        self.end = end

    def contains(self, value: int) -> bool:
        return self.start <= value <= self.end
    
    def overlaps(self, other: 'Range') -> bool:
        return not (self.end < other.start or self.start > other.end)
    
    def join(self, other: 'Range') -> 'Range':
        return Range(min(self.start, other.start), max(self.end, other.end))

    def count(self) -> int:
        return self.end - self.start + 1

def readTask(lines: list[str]) -> tuple[list[Range], list[int]]:
    ranges = []
    values = []
    for line in lines:
        if '-' in line:
            parts = line.split('-')
            if len(parts) != 2:
                raise ValueError(f"Invalid range format: {line}")
            start, end = map(int, parts)
            ranges.append(Range(start, end))
        else:
            values.append(int(line))
    return ranges, values

def countValidValues(ranges: list[Range], values: list[int]) -> int:
    count = 0
    for value in values:
        if any(r.contains(value) for r in ranges):
            count += 1
    return count

def countRangeValues(ranges: list[Range]) -> int:
    while True:
        new_ranges = []
        merged = []
        for i in range(len(ranges)):
            if i in merged:
                continue
            current = ranges[i]
            for j in range(i + 1, len(ranges)):
                if j in merged:
                    continue
                other = ranges[j]
                if current.overlaps(other):
                    merged += [i, j]
                    merged_range = current.join(other)
                    new_ranges.append(merged_range)
                    break
            if i not in merged:
                new_ranges.append(current)
        ranges = new_ranges
        if len(merged) == 0:
            break
    return sum(r.count() for r in ranges)
    

if __name__ == "__main__":
    test_input = """
3-5
10-14
16-20
12-18

1
5
8
11
17
32
"""

    lines = [line.strip() for line in test_input.strip().split('\n') if line.strip()]
    ranges, values = readTask(lines)
    res = countValidValues(ranges, values)
    assert res == 3
    print("Part 1 Test passed.")

    with open("05.txt", "r") as f:
        lines = [line.strip() for line in f.readlines() if line.strip()]
    ranges, values = readTask(lines)
    res = countValidValues(ranges, values)
    print("Part 1 Result:", res)

    # Part 2

    lines = [line.strip() for line in test_input.strip().split('\n') if line.strip()]
    ranges, values = readTask(lines)
    res = countRangeValues(ranges)
    assert res == 14
    print("Part 2 Test passed.")

    with open("05.txt", "r") as f:
        lines = [line.strip() for line in f.readlines() if line.strip()]
    ranges, values = readTask(lines)
    res = countRangeValues(ranges)
    print("Part 2 Result:", res)
