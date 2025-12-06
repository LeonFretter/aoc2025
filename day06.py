from functools import reduce
import operator

def readNumbers(lines: list[str]) -> list[list[int]]:
    res = []
    for line in lines[:-1]:
        res.append([int(s) for s in line.split()])
    return res

def readNumberColumns(lines: list[str]) -> list[list[int]]:
    columns: list[list[int]] = []

    for line in lines[:-1]: # ignore opline
        for x in range(len(line)):
            char = line[x]
            if str.isnumeric(char):
                if len(columns) <= x:
                    columns.append([char])
                else:
                    columns[x].append(char)
            elif str.isspace(char):
                if len(columns) <= x:
                    columns.append([])
    return columns

def groupNumberColumns(columns: list[list[int]]) -> list[list[list[int]]]:
    res: list[list[list[int]]] = []
    current: list[list[int]] = []
    for column in columns:
        if len(column) == 0:
            if len(current) > 0:
                res.append(current)
                current = []
        else:
            current.append(column)
    if len(current) > 0:
        res.append(current)
    return res

def readOperations(lines: list[str]) -> list[str]:
    return [s for s in lines[-1].split()]

def readExercises(lines: list[str]) -> list[tuple[list[int], str]]:
    nums = readNumbers(lines)
    ops = readOperations(lines)
    
    res = []
    for x in range(len(ops)):
        col = [line[x] for line in nums]
        op = ops[x]
        res.append((col, op))
    return res

def readExercisesTwo(lines: list[str]) -> list[tuple[list[int], str]]:
    ops = readOperations(lines)
    columns = readNumberColumns(lines)
    groups = groupNumberColumns(columns)
    assert len(groups) == len(ops)

    res: list[tuple[list[int], str]] = []

    for i in range(len(groups)-1, -1, -1):
        group = groups[i]
        op = ops[i]
        nums: list[int] = []
        for x in range(len(group)-1, -1, -1):
            concat = ''.join(str(digit) for digit in group[x])
            num = int(concat)
            nums.append(num)
        res.append((nums, op))

    return res

def solveExercise(ex: tuple[list[int], str]) -> int:
    nums, op = ex
    if op == '*':
        return reduce(operator.mul, nums, 1)
    elif op == '+':
        return sum(nums)
    else:
        raise Exception("Unknown operator")
    
def solveExercises(exs: list[tuple[list[int], str]]) -> list[int]:
    return [solveExercise(ex) for ex in exs]

def solvePartOne(lines: list[str]) -> int:
    exs = readExercises(lines)
    return sum(solveExercises(exs))

def solvePartTwo(lines: list[str]) -> int:
    exs = readExercisesTwo(lines)
    return sum(solveExercises(exs))

if __name__ == "__main__":
    txt = """
123 328  51 64 
 45 64  387 23 
  6 98  215 314
*   +   *   + 
"""
    lines = txt.strip().splitlines()
    res = solvePartOne(lines)
    assert res == 4277556
    print("Part 1 Test passed")

    with open('06.txt') as f:
        lines = [line.strip() for line in f.readlines() if line.strip()]
        res = solvePartOne(lines)
        print("Part 1:", res)

    lines = txt.strip().splitlines()
    res = solvePartTwo(lines)
    assert res == 3263827
    print("Part 2 test passed")

    with open("06.txt") as f:
        lines = [line.strip() for line in f.readlines() if line.strip()]
        res = solvePartTwo(lines)
        print("Part 2:", res)