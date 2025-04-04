import re
from utils import get_day_input

def exec_mul(match):
    m = re.match(r'mul\((\d+),(\d+)\)', match)
    return int(m.group(1)) * int(m.group(2))

def eval_valid_instructions(instructions):
    matches = re.findall(r'mul\(\d+,\d+\)', instructions)
    partial = 0
    for match in matches:
        partial += exec_mul(match)
    return partial

text = get_day_input(3)
lines = text.splitlines()

result = 0
for line in lines:
    result += eval_valid_instructions(line)

print("Part 1:", result)

result = 0
line = "".join(lines)
donts = line.split('don\'t()')
result += eval_valid_instructions(donts[0])# sum everything before the first don't
for dont in donts[1:]:
    instructions = dont.split('do()')[1:] # discard the first element that is between don't and do
    for instruction in instructions:
        result += eval_valid_instructions(instruction)

print("Part 2:", result)
    