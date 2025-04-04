import re
from utils import get_day_input


def find_index(l, val):
    try:
        i = l.index(val)
        return i
    except ValueError:
        return -1


def validate_update(upd, rules, index=False):
    for rule in rules:
        i = find_index(upd, rule[0])
        j = find_index(upd, rule[1])
        if i >= 0 and j >= 0 and not i < j:
            if index:
                return False, i, j
            else:
                return False
    if index:
        return True, i, j
    else:
        return True


text = get_day_input(5)

rules = re.findall(r"(\d+)\|(\d+)", text)
rules = [tuple(map(int, rule)) for rule in rules]

updates = text.split()
updates = [re.findall(r"^(\d+(?:,\d+)*)$", line) for line in updates]
updates = [list(map(int, line[0].split(","))) for line in updates if line]

valid_updates = []
invalid_updates = []
checksum = 0
for upd in updates:

    if validate_update(upd, rules):
        valid_updates.append(upd)
        checksum += upd[len(upd) // 2]
    else:
        invalid_updates.append(upd)


# print(rules)
# print("Valid updates:", valid_updates)
print("Part 1:", checksum)

checksum = 0
for upd in invalid_updates:
    ret, i0, i1 = validate_update(upd, rules, index=True)
    while not ret:
        upd[i0], upd[i1] = upd[i1], upd[i0]
        ret, i0, i1 = validate_update(upd, rules, index=True)
    checksum += upd[len(upd) // 2]
print("Part 2:", checksum)
