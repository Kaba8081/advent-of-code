# 'Advent of code' solution for year 2026 day 1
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

def part_1_and_2(line: list[str], most_common: bool = True):
    occurences = dict()

    for number in line:
        existing = occurences.get(number, 0)
        occurences[number] = existing + 1

    sorted_occurences = {
        key: value for key,
        value in sorted(occurences.items(),
                        key=lambda item: item[1],
                        reverse=most_common)}

    result = 1
    for record in list(sorted_occurences.items())[0:3]:
        result *= int(record[0])

    print(f"{"part 1:" if most_common else "part 2:"}: {result}")
    return

if __name__ == "__main__":
    inputs = _get_input()
    if not inputs:
        print("Error! Input file is empty!")
        sys.exit()

    part_1_and_2(inputs, most_common=True)
    part_1_and_2(inputs, most_common=False)

    sys.exit()
