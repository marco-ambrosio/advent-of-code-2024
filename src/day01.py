import re
import numpy as np
from collections import Counter

from utils import get_day_input

text = get_day_input(1)
data = text.splitlines()

regex = re.compile(r'\d+')
data = list(map(lambda x: list(map(int, regex.findall(x))), data))
data_arr = np.array(data)

data_arr[:, 0] = np.sort(data_arr[:, 0])
data_arr[:, 1] = np.sort(data_arr[:, 1])

result = np.sum(np.abs(data_arr[:, 1] - data_arr[:, 0]))

print("Part 1: ", result)

count_right = Counter(data_arr[:, 0].tolist())
count_left = Counter(data_arr[:, 1].tolist())

occurencies = np.array(list(map(lambda x: x[0] * x[1], count_right.items())))
similarity = list(map(lambda x: count_left.get(x, 0), count_right.keys()))

result2 = np.array(similarity) * np.array(occurencies)

print("Part 2: ", np.sum(result2))



