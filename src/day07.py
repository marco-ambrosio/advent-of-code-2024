import math
from tqdm import tqdm

from utils import get_day_input

# text = """\
# 190: 10 19
# 3267: 81 40 27
# 83: 17 5
# 156: 15 6
# 7290: 6 8 6 15
# 161011: 16 10 13
# 192: 17 8 14
# 21037: 9 7 18 13
# 292: 11 6 16 20"""


def concatenate(a, b):
    return a * 10 ** (math.ceil(math.log10(b + 1))) + b


def can_get_result(result, current_value, idx, all_values):
    if idx >= len(all_values):
        if current_value == result:
            return True
        else:
            return False

    return can_get_result(result, current_value + all_values[idx], idx + 1, all_values) or can_get_result(
        result, current_value * all_values[idx], idx + 1, all_values
    )


def can_get_result2(result, current_value, idx, all_values):
    if idx >= len(all_values):
        if current_value == result:
            return True
        else:
            return False
    return (
        can_get_result2(result, current_value + all_values[idx], idx + 1, all_values)
        or can_get_result2(result, current_value * all_values[idx], idx + 1, all_values)
        or can_get_result2(result, concatenate(current_value, all_values[idx]), idx + 1, all_values)
    )


if __name__ == "__main__":
    text = get_day_input(7)
    lines = []
    for line in text.strip().splitlines():
        result, operands = line.split(":")
        result = int(result.strip())
        operands = list(map(int, operands.split()))
        lines.append((result, operands))

    total = 0
    for result, operands in tqdm(lines):
        if can_get_result(result, operands[0], 1, operands):
            total += result
    print(f"Part 1: {total}")

    total = 0
    for result, operands in tqdm(lines):
        if can_get_result2(result, operands[0], 1, operands):
            total += result
    print(f"Part 2: {total}")
