# 'Advent of code' solution for year {year} day {day}
import os
import sys

DIR_PATH = os.path.dirname(os.path.realpath(__file__))

def _get_input():
    content = None
    if os.path.isfile(os.path.join(DIR_PATH, "input.txt")):
        with open(os.path.join(DIR_PATH, "input.txt"), "r", encoding="utf-8") as file:
            content = file.read().strip().splitlines()
        return content
    else:
        print("Error! Input file does not exist!")
        sys.exit()

ORDER_MAP = {
    'r': 1,
    'o': 2,
    'y': 3,
    'g': 4,
    'b': 5,
    'v': 6,
}
OPTIMIZED_MAP = {
    'r': 1,
    'o': 6,
    'y': 5,
    'g': 4,
    'b': 3,
    'v': 2,
}


def part_1(i: list[str]) -> int:
    prev_val = ORDER_MAP['r']
    result = 0
    
    for num in i[0]:
        curr_val = ORDER_MAP[num]

        if curr_val == prev_val:
            result += 6
        elif prev_val > curr_val:
            result += 6 - prev_val + curr_val
        else:
            result += curr_val - prev_val

        prev_val = int(curr_val)

    return result

def part_2(i: list[str]) -> int:
    optimized = sorted(i[0], key=lambda x: OPTIMIZED_MAP[x], reverse=False)

    return part_1(["".join(optimized)])

if __name__ == "__main__":
    inputs = _get_input()
    if not inputs:
        print("Error! Input file is empty!")
        sys.exit()

    print(f"part 1: {part_1(inputs)}")
    print(f"part 2: {part_2(inputs)}")

    sys.exit()
