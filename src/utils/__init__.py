from pathlib import Path
import matplotlib.pyplot as plt

def get_day_input(day: int) -> str:
    file = Path(__file__).parents[2] / f"resources/day{day:02}.txt"
    if not file.exists():
        raise FileNotFoundError(f"Input file for day {day} not found in {file}")
    with open(file, "r") as f:
        return f.read().strip()

def plot_grid(grid):
    plt.imshow(grid, cmap='Greys', interpolation='nearest')
    plt.colorbar(ticks=[0, 1, 2], label='0: Empty, 1: Obstacle, 2: Guard')
    plt.title('Grid Representation')
    plt.show()