import re
import numpy as np  

from utils import get_day_input

def validate_arr(arr):
    if np.any(np.abs(arr) < 1) or np.any(np.abs(arr) > 3):
        return False, np.sum((np.abs(arr) > 3) ^ (np.abs(arr) < 1))

    if np.all(arr > 0) or np.all(arr < 0):
        return True, 0

    return False, min(np.sum(arr > 0), np.sum(arr < 0))

regex = re.compile(r'\d+')

result = []

text = get_day_input(2)
lines = text.splitlines()

for line in lines:
    num_list = tuple(map(int, regex.findall(line)))
    num_list = np.array(num_list)

    diff = num_list[1:] - num_list[:-1]

    res, n_anomalies = validate_arr(diff)
    result.append(res)
    if not res:
        print("Anomalies: ", n_anomalies)

print("Part 1: ", result.count(True))


for i, (line, res) in enumerate(zip(lines, result)):
    if not res:
        num_list = tuple(map(int, regex.findall(line)))
        num_list = np.array(num_list)
    
