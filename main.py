import route_grid as rg
import time
import copy
from mts_search import MTS_Solver
import random
import time
from mt_adaptive_astar import MT_Adaptive_AStar

def mts_test(grid, start_loc, target_start_loc):
    solver = MTS_Solver(grid)
    curr_solver = start_loc
    curr_target = target_start_loc
    
    route = [curr_solver]
    steps = 0

    while curr_solver != curr_target:
        # Solver's turn
        curr_solver = solver.solver_move(curr_solver, curr_target)
        print("SOLVER MOVE: to ",curr_solver)
        route.append(curr_solver)
        
        if curr_solver == curr_target:
            break
            
        # Target's turn: Article says target must be slower
        # Let's say target moves 80% of the time. In 20% of the turns, the Solver moves while the target stays stationary. 
        # This is how the target "loses a step".
        if random.random() < 0.8:
            t_neighbors = solver.get_neighbors(curr_target)
            if t_neighbors:
                new_target = random.choice(t_neighbors) # Target moves randomly 
                solver.target_move(curr_solver, curr_target, new_target)
                print("TARGET MOVE: to ",new_target)
                curr_target = new_target
        
        steps += 1
        if steps > 5000: # Safety break
            print("Failed to catch target in time.")
            break
            
    print(f"Target caught in {len(route)} moves!")
    print("The route is:", route)
    return route

def mt_adaptive_test(grid, start_loc, target_start_loc):
    # Initialize the Koenig MT-Adaptive A* Solver
    solver = MT_Adaptive_AStar(grid)
    
    curr_solver = start_loc
    curr_target = target_start_loc
    
    route = [curr_solver]
    total_expansions = 0
    num_searches = 0
    steps = 0

    while curr_solver != curr_target:
        # 1. SEARCH: Perform A* search to find a path
        num_searches += 1
        g_values, closed_list, parent = solver.a_star(curr_solver, curr_target)

        if not g_values or curr_target not in g_values:
            print("Target is unreachable.")
            break

        total_expansions += len(closed_list)
        g_target = g_values[curr_target]

        # 2. UPDATE: Update h-values for expanded states
        solver.update_h_values(g_values, curr_target, g_target)

        # 3. MOVE: Move along the discovered path 
        # Extract the path from the parent pointers
        path = []
        temp = curr_target
        while temp is not None:
            path.append(temp)
            temp = parent[temp]
        path.reverse() # path is from solver to target

        # Move one step at a time along this path
        for next_step in path[1:]: #Skip the current position
            # SOLVER TURN:
            curr_solver =  next_step
            route.append(curr_solver)
            print(f"SOLVER MOVE: to {curr_solver}")

            if curr_solver == curr_target:
                break

            # 4. TARGET TURN: Target moves with 80% probability
            if random.random() < 0.8:
                t_neighbors = solver.get_neighbors(curr_target)
                if t_neighbors:
                    new_target = random.choice(t_neighbors) # [Cite: 5.1]

                    # 5. CORRECT: Target moved, so correct h-table
                    solver.correct_h_values(curr_target, new_target)

                    print(f"TARGET MOVE: to {new_target}")
                    curr_target = new_target
                    
                    # If target moves, we must STOP moving and re-plan 
                    break
        
        steps += 1
        if steps > 5000:
            print("Failed to catch target.")
            break

    avg_expansions = total_expansions / num_searches if num_searches > 0 else 0
    print(f"Target caught in {len(route)} moves and {num_searches} searches!")
    print(f"Average expansions per search: {round(avg_expansions, 2)}")
    print("The route is:", route)
    return route

def run_comparison():
    print("Generating a fresh random grid for this session...")
    # 1. Generate and save a NEW grid one time [cite: 270, 391]
    new_grid_data, r, c, s_loc, t_loc = rg.generate_random_grid(obstacle_ratio=0.25)
    rg.save_grid_to_file(new_grid_data, r"grids/grid_random_test")
    
    # 2. Load that specific grid so both algorithms use the same start/target
    grid, start_loc, target_start_loc = rg.create_grid(3)

    # 3. Use a copy to ensure MT-Adaptive A* starts with a clean slate
    grid_copy = copy.deepcopy(grid)

    print(f"\n--- Testing on {r}x{c} Grid ---")

    # Test 1: Original MTS (Ishida & Korf)
    print("\n[Algorithm 1: MTS]")    
    start_time = time.time()
    mts_test(grid, start_loc, target_start_loc)

    print("Total Time:", round(time.time() - start_time, 4))

    # Test 2: MT-Adaptive A* (Sven Koenig)
    print("\n[Algorithm 2: MT-Adaptive A*]")
    start_time = time.time()
    mt_adaptive_test(grid_copy, start_loc, target_start_loc)

    print("Total Time:", round(time.time() - start_time, 4))

if __name__ == "__main__":
    run_comparison()