from utils import get_day_input

def is_safe(report):
    """
    Check if a report is safe without removing any level.
    """
    diffs = [report[i + 1] - report[i] for i in range(len(report) - 1)]
    increasing = all(1 <= diff <= 3 for diff in diffs)
    decreasing = all(-3 <= diff <= -1 for diff in diffs)
    return increasing or decreasing


def is_safe_with_dampener(report):
    """
    Check if a report is safe with the Problem Dampener (removing one level).
    """
    if is_safe(report):
        return True

    # Try removing each level and check if the remaining report is safe
    for i in range(len(report)):
        modified_report = report[:i] + report[i + 1:]
        if is_safe(modified_report):
            return True

    return False


def count_safe_reports(data, use_dampener=False):
    """
    Count the number of safe reports in the data.
    """
    safe_count = 0
    for line in data:
        report = list(map(int, line.split()))
        if use_dampener:
            if is_safe_with_dampener(report):
                safe_count += 1
        else:
            if is_safe(report):
                safe_count += 1
    return safe_count


# Example usage
if __name__ == "__main__":
    text = get_day_input(2)
    data = text.splitlines()

    # Part 1: Count safe reports without the Problem Dampener
    part1_result = count_safe_reports(data, use_dampener=False)
    print(f"Part 1: {part1_result} safe reports")

    # Part 2: Count safe reports with the Problem Dampener
    part2_result = count_safe_reports(data, use_dampener=True)
    print(f"Part 2: {part2_result} safe reports")