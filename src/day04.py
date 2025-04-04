import re
from utils import get_day_input

def extract_diagonals(matrix):
    """
    Extract all diagonals (top-left to bottom-right) and anti-diagonals (top-right to bottom-left) from a matrix.
    """
    rows = len(matrix)
    cols = len(matrix[0])
    diagonals = []
    anti_diagonals = []

    # Extract top-left to bottom-right diagonals
    for col in range(cols):  # Start from the first row
        diagonal = []
        i, j = 0, col
        while i < rows and j < cols:
            diagonal.append(matrix[i][j])
            i += 1
            j += 1
        diagonals.append(diagonal)

    for row in range(1, rows):  # Start from the first column (excluding top-left corner)
        diagonal = []
        i, j = row, 0
        while i < rows and j < cols:
            diagonal.append(matrix[i][j])
            i += 1
            j += 1
        diagonals.append(diagonal)

    # Extract top-right to bottom-left anti-diagonals
    for col in range(cols):  # Start from the first row
        anti_diagonal = []
        i, j = 0, col
        while i < rows and j >= 0:
            anti_diagonal.append(matrix[i][j])
            i += 1
            j -= 1
        anti_diagonals.append(anti_diagonal)

    for row in range(1, rows):  # Start from the last column (excluding top-right corner)
        anti_diagonal = []
        i, j = row, cols - 1
        while i < rows and j >= 0:
            anti_diagonal.append(matrix[i][j])
            i += 1
            j -= 1
        anti_diagonals.append(anti_diagonal)

    return diagonals + anti_diagonals

def match_X_MAS(square):
    if re.match("M.M", square[0]) and re.match(".A.", square[1]) and re.match("S.S", square[2]):
        return True
    if re.match("M.M", square[2]) and re.match(".A.", square[1]) and re.match("S.S", square[0]):
        return True
    return False

def find_X_MAS(square):
    if match_X_MAS(square):
        return True
    
    # transpose the square
    squareT = ["".join([square[j][i] for j in range(len(square))]) for i in range(len(square[0]))]
    if match_X_MAS(squareT):
        return True
    
    return False

if __name__ == "__main__":

    target = "XMAS"
    regex = re.compile(target)

    text = get_day_input(4)
    lines = text.splitlines()
    lines = [line.strip() for line in lines]

    cnt = 0
    for i, line in enumerate(lines):
        cnt += len(regex.findall(line))
        cnt += len(regex.findall(line[::-1]))

    # Create a list containing the columns
    columns = ["".join([line[i] for line in lines]) for i in range(len(lines))]
    for i, column in enumerate(columns):
        cnt += len(regex.findall(column))
        cnt += len(regex.findall(column[::-1]))

    # Create a list containing the diagonals
    diagonals = extract_diagonals(lines)
    for diagonal in diagonals:
        cnt += len(regex.findall("".join(diagonal)))
        cnt += len(regex.findall("".join(diagonal[::-1])))

    print("Part 1:", cnt)


    # Part 2
    cnt = 0
    width, height = 3, 3 

    for i in range(len(lines) - height + 1):
        for j in range(len(lines[0]) - width + 1):
            square = [line[j:j+width] for line in lines[i:i+height]]
            
            if tmp:=find_X_MAS(square):
                cnt += 1
                # print("Found XMAS at", i, j)
                # print(square)
                # print()

    print("Part 2:", cnt)