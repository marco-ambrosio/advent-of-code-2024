import numpy as np
from itertools import combinations

from utils import *

def is_valid(node, grid):
    return np.all(node >= 0) and np.all(node < grid.shape)

text = """\
............
........0...
.....0......
.......0....
....0.......
......A.....
............
............
........A...
.........A..
............
............"""

if __name__ == "__main__":
    text = get_day_input(8)

    frequencies = {f: i + 1 for i, f in enumerate(set(text.replace('\n', '').replace('.', '').strip()))}

    lines = text.strip().splitlines()
    N, M = len(lines), len(lines[0])
    grid = np.zeros((N, M), dtype=int)
    for i, line in enumerate(lines):
        for j, char in enumerate(line):
            if char in frequencies:
                grid[i, j] = frequencies[char]
    
    antinodes = np.zeros_like(grid)
    
    for f in frequencies:
        idxs = np.argwhere(grid == frequencies[f])
        
        for node_a, node_b in combinations(idxs, 2):
            d = node_b - node_a
            antinode0 = node_a - d
            if is_valid(antinode0, grid):
                antinodes[tuple(antinode0)] += 1
            antinode1 = node_b + d
            if is_valid(antinode1, grid):
                antinodes[tuple(antinode1)] += 1

    print("Part 1:", np.sum(antinodes > 0))


    antinodes = np.zeros_like(grid)
    
    for f in frequencies:
        idxs = np.argwhere(grid == frequencies[f])
        
        for node_a, node_b in combinations(idxs, 2):
            d = node_b - node_a
            antinode = node_a - d
            while is_valid(antinode, grid):
                antinodes[tuple(antinode)] += 1
                antinode = antinode - d
            antinode = node_b + d
            while is_valid(antinode, grid):
                antinodes[tuple(antinode)] += 1
                antinode = antinode + d

    print("Part 2:", np.sum(antinodes + grid > 0))
            
    
