import pandas as pd
import numpy as np

class MTS_Solver:
    def __init__(self, grid):
        self.grid = grid
        self.rows = grid.shape[0]
        self.cols = grid.shape[1]
        # MTS maintains a matrix h(x,y). Use dict for sparsity.
        self.h_table = {}
    
    def get_h(self, solver_loc, target_loc):
        """ Returns h(x,y).
        Initialize to Manhattan distance (admissibile)
        """
        self.h_table[(solver_loc, target_loc)] = abs(solver_loc[0] - target_loc[0]) + \
                                                     abs(solver_loc[1] - target_loc[1])
        return self.h_table[(solver_loc, target_loc)]


    def get_neighbors(self, location):
            """        
            Returns the neighboring locations of location
            """
            neighbors = []
            x, y = location
            for dx, dy in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                nx, ny = x + dx, y + dy
                if 0 <= nx < self.rows and 0 <= ny < self.cols:
                    if self.grid[nx, ny] != '@': # Your blocked char [cite: 367]
                        neighbors.append((nx, ny))
            return neighbors
    
    def solver_move(self, solver_loc, target_loc):
        """
        Executes one step for the Problem Solver
        """
        neighbors = self.get_neighbors(solver_loc)

        # 1. Calculate f(x', y) = h(x', y) + 1 for each neighbor
        f_values = {nx: self.get_h(nx, target_loc) + 1 for nx in neighbors}

        # 2. Move to neighbor with minimum f value
        best_neighbor = min(f_values, key=f_values.get)

        # 3. Update the h(x, y)
        # h(x, y) = max(h(x, y), min_over_neighbors(h(x', y) + 1))
        min_f = f_values[best_neighbor]
        self.h_table[(solver_loc, target_loc)] = max(self.get_h(solver_loc, target_loc), min_f)

        return best_neighbor
    
    def target_move(self, solver_loc, old_target_loc, new_target_loc):
         """
         Updates heuristic based on target's move 
         """
         # 1. Calculate h(x, y') for the target new position
         h_at_new = self.get_h(solver_loc, new_target_loc)

         # 2. Update the value of h(x, y)
         self.h_table[(solver_loc, old_target_loc)] = max(self.get_h(solver_loc, old_target_loc), h_at_new - 1)

         