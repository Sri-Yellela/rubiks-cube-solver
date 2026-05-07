# Sri Yellela
# CS 5800 Algorithms
# Summer 2024
# # performance_analysis.py

import time
import matplotlib.pyplot as plt
from cube_model import Cube, scramble_cube, create_pruning_table, apply_move, ida_star, heuristic

# Define a function to run the performance analysis
def performance_analysis():
    scramble_depths = list(range(1, 5))  # Test from 1 to 5 scramble moves
    times = []

    for depth in scramble_depths:
        cube = Cube()
        scramble_cube(cube, depth)
        start_time = time.time()
        move_set = ['U', "U'", 'D', "D'", 'F', "F'", 'B', "B'", 'L', "L'", 'R', "R'"]
        pruning_table = create_pruning_table(cube, move_set, lambda c, m: apply_move(c, m), heuristic)
        solution = ida_star(cube, heuristic, move_set)
        end_time = time.time()
        elapsed_time = end_time - start_time
        times.append(elapsed_time)
        print(f"Scramble Depth: {depth}, Time Taken: {elapsed_time} seconds, Solution: {solution}")

    # Plotting the results
    plt.figure(figsize=(10, 6))
    plt.plot(scramble_depths, times, marker='o', linestyle='-', color='b')
    plt.title('IDA* Algorithm Performance Analysis')
    plt.xlabel('Number of Scramble Moves')
    plt.ylabel('Time Taken (seconds)')
    plt.grid(True)
    plt.show()

# Run the performance analysis
if __name__ == "__main__":
    performance_analysis()
