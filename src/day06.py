import numpy as np
from matplotlib import pyplot as plt
from enum import Enum
from tqdm import tqdm

from utils import get_day_input

class Actions(Enum):
    UP = 0
    RIGHT = 1
    DOWN = 2
    LEFT = 3

    def next(self):
        return self.__class__((self.value + 1) % len(self.__class__))
            
    def apply(self, position):
        if self == self.UP:
            return position[0] -1, position[1]
        elif self == self.RIGHT:
            return position[0], position[1] + 1
        elif self == self.DOWN:
            return position[0] + 1, position[1]
        elif self == self.LEFT:
            return position[0], position[1] - 1
        else:
            raise ValueError("Invalid action")
        # match self:
        #     case self.UP:
        #         return position[0] -1, position[1]
        #     case self.RIGHT:
        #         return position[0], position[1] + 1
        #     case self.DOWN:
        #         return position[0] + 1, position[1]
        #     case self.LEFT:
        #         return position[0], position[1] - 1
        #     case _:
        #         raise ValueError("Invalid action")


def parse_input(text: str):
    lines = text.strip().split("\n")
    grid = np.zeros((len(lines), len(lines[0])), dtype=int)
    for i, line in enumerate(lines):
        for j, char in enumerate(line):
            if char == '.':
                continue
            elif char == '#':
                grid[i, j] = 1
            elif char == '^':
                grid[i, j] = 2
    return grid

def plot_grid(grid):
    plt.imshow(grid, cmap='Greys', interpolation='nearest')
    plt.colorbar(ticks=[0, 1, 2], label='0: Empty, 1: Obstacle, 2: Guard')
    plt.title('Grid Representation')
    plt.show()

if __name__ == "__main__":
    # Sample input: part1 result is 41, part 2 result is 6
#     text = """\
# ....#.....
# .........#
# ..........
# ..#.......
# .......#..
# ..........
# .#..^.....
# ........#.
# #.........
# ......#..."""
    text = get_day_input(6)
    grid = parse_input(text)
    # plot_grid(grid)

    path = np.copy(grid)
    guard = np.unravel_index(np.argmax(path), path.shape)
    action = Actions.UP
    while True:
        next_move = action.apply(guard)
        if next_move[0] < 0 or next_move[0] >= path.shape[0] or next_move[1] < 0 or next_move[1] >= path.shape[1]:
            break
        if path[next_move] == 1:
            action = action.next()
            continue
        path[next_move] = path[guard] + 1
        guard = np.unravel_index(np.argmax(path), path.shape)

    path[path > 2] = 2
    # plot_grid(path)

    print("Part 1:", np.sum(path == 2))

    candidates = np.where(path == 2)
    loop = 0
    for i, j in tqdm(zip(*candidates)):
        # add an obstacle on the path
        path = np.copy(grid)
        path[i, j] = 1

        # store the actions for each cell
        actions = np.ones_like(path, dtype=int) * -1
        action = Actions.UP
        guard = np.unravel_index(np.argmax(path), path.shape)
        while True:
            next_move = action.apply(guard)
            if next_move[0] < 0 or next_move[0] >= path.shape[0] or next_move[1] < 0 or next_move[1] >= path.shape[1]:
                break
            if path[next_move] >= 2 and actions[guard] >= 0 and Actions(actions[guard]) == action:
                loop += 1
                break
            if path[next_move] == 1:
                action = action.next()
                continue
            path[next_move] = path[guard] + 1
            actions[guard] = action.value
            guard = np.unravel_index(np.argmax(path), path.shape)

    print("Part 2:", loop)








