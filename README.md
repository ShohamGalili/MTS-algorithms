# Moving-Target Search (MTS) Comparison Project

[cite_start]This project implements and compares two primary algorithms for **Moving-Target Search**, where an agent (hunter) must catch a target (prey) moving within a gridworld. [cite_start]The implementation focuses on the efficiency of local heuristic updates versus incremental global path searching.

---

## Project Overview
[cite_start]The goal of the agent is to occupy the same cell as the target[cite: 65]. [cite_start]The environment is a discrete grid where cells are either unblocked (white) or blocked (black/obstacles)[cite: 47, 68].



The project compares:
1. [cite_start]**Original MTS (Ishida & Korf):** A local search strategy that moves one step at a time and updates the $h$-value of the current state only[cite: 543].
2. [cite_start]**MT-Adaptive $A^*$ (Koenig & Likhachev):** An incremental heuristic search that updates the $h$-values of all expanded states after a full $A^*$ search[cite: 14, 170].

---

## Algorithms Implemented

### 1. Original MTS (Local Search) [cite: 543]
* [cite_start]**Strategy**: The agent performs a local lookahead to find the adjacent neighbor with the minimum $f$-value[cite: 543].
* [cite_start]**Heuristic Update**: It updates the $h$-value of the current state to stay consistent with its neighbors[cite: 543].
* **Performance**: This method often leads to "vibration" (moving back and forth) as it learns the terrain one cell at a time.

### 2. MT-Adaptive $A^*$ (Global Incremental Search) [cite: 14]
* **Strategy**: The agent finds a shortest presumed unblocked path to the target using $A^*$[cite: 38, 147].
* **Update Rule**: After each search, it updates $h$-values for all expanded states: $h(s) := g(s_{target}) - g(s)$[cite: 171, 305].
* [cite_start]**Correction Rule**: When the target moves, it corrects the $h$-table to maintain consistency: $h'(s) := \max(H(s, s'_{target}), h(s) - h(s'_{target}))$[cite: 194, 305].
* [cite_start]**Advantage**: It is significantly faster than isolated $A^*$ searches and $D^*$ Lite in many moving-target scenarios[cite: 15, 497].



---

## Experimental Setup
* **Grid Size**: Randomly generated dimensions between 5x5 and 20x20.
* [cite_start]**Obstacle Ratio**: Randomly placed obstacles (typically 20% to 25%)[cite: 270].
* [cite_start]**Target Movement**: The target moves randomly to adjacent cells[cite: 391].
* **Movement Constraints**: The target moves more slowly than the agent (e.g., 80% probability) to guarantee a catch[cite: 67].
* [cite_start]**Heuristic**: Both algorithms use **Manhattan Distance** as the initial informed heuristic $H$[cite: 149, 311].

---

## File Structure
* `main.py`: The entry point that generates a fresh grid and runs both algorithms on the identical map for a fair comparison.
* `route_grid.py`: Contains logic for grid generation, saving/loading maps, and the `create_grid` utility.
* `mts_search.py`: Implementation of the original local MTS algorithm.
* `mt_adaptive_astar.py`: Implementation of the MT-Adaptive $A^*$ algorithm (Eager version)[cite: 303].

---

## [cite_start]Performance Metrics [cite: 489, 525]
To evaluate the algorithms, the project tracks metrics similar to those reported in Table 1 of the article:
| Metric | Description |
| :--- | :--- |
| **Moves until caught** | [cite_start]Total steps taken by the agent to reach the target's cell[cite: 488]. |
| **Total Searches** | [cite_start]Number of times a pathfinding algorithm was invoked[cite: 488]. |
| **Expansions per search** | [cite_start]How many nodes were processed in the CLOSED list[cite: 489]. |
| **Total Runtime** | [cite_start]Computational time required to complete the chase[cite: 489]. |

---

## How to Run
1. **Compare Algorithms**: Run `python main.py`. This will generate one random grid and execute both solvers sequentially on that same grid.
2. **Generate New Maps**: Run `python route_grid.py` to overwrite the `grid_random_test` file with a new layout.

---

## References
* Koenig, S., Likhachev, M., & Sun, X. (2007). *Speeding up Moving-Target Search*. AAMAS '07[cite: 28].
* Ishida, T., & Korf, R. E. (1991). *Moving Target Search*. [cite_start]IJCAI[cite: 543].