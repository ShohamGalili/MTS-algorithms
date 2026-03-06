import heapq

class MT_Adaptive_AStar:
    def __init__(self, grid):
        self.grid = grid
        self.rows = grid.shape[0]
        self.cols = grid.shape[1]
        # MTS maintains a matrix h(x,y). Use dict for sparsity.
        self.h_table = {}
    
    def get_initial_h(self, s, target):
        """
        Standard Manhattan Distance [cite: 4.1 Notation]
        """
        return abs(s[0] - target[0]) + abs(s[1] - target[1])
    
    def get_h(self, s, target):
        if (s, target) not in self.h_table:
            self.h_table[(s, target)] = self.get_initial_h(s, target)
        return self.h_table[(s, target)]
    
    def a_star(self, start, target):
        """Standard A* search [cite: 4.2 Review of A*]"""
        open_list = [(self.get_h(start, target), 0, start)]
        g_values = {start: 0}
        closed_list = {}
        parent = {start: None}

        while open_list:
            f, g, current = heapq.heappop(open_list)
            if current == target:
                return g_values, closed_list, parent

            if current in closed_list: continue
            closed_list[current] = g

            for dx, dy in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                neighbor = (current[0] + dx, current[1] + dy)
                if 0 <= neighbor[0] < self.rows and 0 <= neighbor[1] < self.cols:
                    if self.grid[neighbor[0], neighbor[1]] != '@':
                        new_g = g + 1
                        if neighbor not in g_values or new_g < g_values[neighbor]:
                            g_values[neighbor] = new_g
                            f = new_g + self.get_h(neighbor, target)
                            heapq.heappush(open_list, (f, new_g, neighbor))
                            parent[neighbor] = current
        return None, closed_list, None
    
    def update_h_values(self, expanded_nodes, target, g_target):
        """
        Update based on search results 
        """
        for s, g_s in expanded_nodes.items():
            self.h_table[(s, target)] = g_target - g_s

    def correct_h_values(self, old_target, new_target):
        """Correct h-values for all known states when target moves [cite: 4.5 Eager MT-Adaptive A*]"""
        # h(s′_target )
        h_diff = self.get_initial_h(old_target, new_target)

        updated_table = {}
        for (s, t_pos), h_val in self.h_table.items():
            if t_pos == old_target:
                new_h = max(self.get_initial_h(s, new_target), h_val - h_diff)
                updated_table[(s, new_target)] = new_h
            else:
                updated_table[(s, t_pos)] = h_val
        self.h_table = updated_table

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