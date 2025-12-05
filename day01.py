def turnleft(current: int, steps: int) -> tuple[int, int]:
    passed_zero = 0
    while steps > 100:
        steps -= 100
        passed_zero += 1
    if current - steps <= 0 and current != 0:
        passed_zero += 1
    return (current - steps) % 100, passed_zero

def turnright(current: int, steps: int) -> tuple[int, int]:
    passed_zero = 0
    while steps > 100:
        steps -= 100
        passed_zero += 1
    if current + steps >= 100:
        passed_zero += 1
    return (current + steps) % 100, passed_zero

def process_instruction(current: int, instruction: str) -> tuple[int, int]:
    direction = instruction[0]
    steps = int(instruction[1:])
    if direction == 'L':
        return turnleft(current, steps)
    elif direction == 'R':
        return turnright(current, steps)
    else:
        raise ValueError(f"Invalid direction: {direction}")

def process_instructions(instructions: list[str]) -> int:
    current = 50
    times_zero = 0
    for instr in instructions:
        current, _ = process_instruction(current, instr)
        if current == 0:
            times_zero += 1
    return times_zero

def process_instructions_two(instructions: list[str]) -> int:
    current = 50
    times_zero = 0
    for instr in instructions:
        current, passed_zero = process_instruction(current, instr)
        times_zero += passed_zero
    return times_zero

if __name__ == "__main__":
    instrs = [
        "L68",
        "L30",
        "R48",
        "L5",
        "R60",
        "L55",
        "L1",
        "L99",
        "R14",
        "L82"
    ]

    res = process_instructions(instrs)
    assert res == 3

    with open("01.txt", "r") as f:
        lines = [line.strip() for line in f.readlines()]
    result = process_instructions(lines)
    print(f"Number of times position 0 is reached: {result}")

    res_two = process_instructions_two(instrs)
    assert res_two == 6

    result_two = process_instructions_two(lines)
    print(f"Number of times position 0 is reached (counting multiple passes): {result_two}")