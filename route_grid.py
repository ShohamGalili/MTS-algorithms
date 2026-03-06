import numpy as np
import random

def create_grid(grid_num=0):
    if grid_num == 0:
        with open(r"grids/grid_0", "rt") as infile:
            return np.matrix([list(line.strip()) for line in infile.readlines()]), (0, 0), (9, 9)
    if grid_num == 1:
        with open(r"grids/grid_1", "rt") as infile:
            return np.matrix([list(line.strip()) for line in infile.readlines()]), (0, 0), (16, 4)
    if grid_num == 2:
        with open(r"grids/grid_2", "rt") as infile:
            return np.matrix([list(line.strip()) for line in infile.readlines()]), (0, 0), (138, 138)
    # New Random Grid Logic
    if grid_num == 3:
        with open(r"grids/grid_random_test", "rt") as infile:
            # Read all lines to create the matrix
            lines = [line.strip() for line in infile.readlines() if line.strip()]
            grid = np.matrix([list(line) for line in lines])
            
            # Dynamically determine the target location (bottom-right corner)
            rows, cols = grid.shape
            start_location = (0, 0)
            target_location = (rows - 1, cols - 1)
            
            return grid, start_location, target_location    

def generate_random_grid(obstacle_ratio=0.25):
    """
    Generates a grid with a random size between 5x5 and 20x20.
    """
    # Randomly choose rows and cols between 5 and 20
    rows = random.randint(5, 10)
    cols = random.randint(5, 10)

    # Initialize grid with open paths
    grid = [['.' for _ in range(cols)] for _ in range(rows)]

    # Define start (top-left) and target (bottom-right)
    start_loc = (0, 0)
    target_loc = (rows - 1, cols - 1)

    for r in range(rows):
        for c in range(cols):
            # Skip start and target locations
            if (r, c) == start_loc or (r, c) == target_loc:
                continue
            
            # Place obstacles based on the ratio [cite: 270]
            if random.random() < obstacle_ratio:
                grid[r][c] = '@'

    return grid, rows, cols, start_loc, target_loc

def save_grid_to_file(grid, filename=r"grids/grid_random"):
    with open(filename, "w") as f:
        for row in grid:
            f.write("".join(row) + "\n")

if __name__ == "__main__":
    new_grid, r_size, c_size, start, target = generate_random_grid(obstacle_ratio=0.25)
    save_grid_to_file(new_grid, r"grids/grid_random_test")

    print(f"Random {r_size}x{c_size} grid generated and saved.")
    print(f"Start: {start}, Target: {target}")
