import heapq
from collections import deque

def initialize_cube():
    return ['W']*9 + ['R']*9 + ['B']*9 + ['G']*9 + ['O']*9 + ['Y']*9

def apply_moves(cube, moves):
    """ Apply a sequence of moves directly to the cube. """
    for move in moves:
        cube = move(cube)
    return cube

def rotate_face(face):
    """ Rotate a single face of the Rubik's Cube 90 degrees clockwise. """
    return [face[6], face[3], face[0], face[7], face[4], face[1], face[8], face[5], face[2]]

# Define rotations for all six faces and their inverse and double rotations.
def rotate_U(cube):
    new_cube = cube[:]
    new_cube[36:45] = rotate_face(cube[36:45])
    temp = cube[0:3]
    new_cube[0:3] = cube[27:30]
    new_cube[27:30] = cube[18:21]
    new_cube[18:21] = cube[9:12]
    new_cube[9:12] = temp
    return new_cube

def rotate_U_prime(cube):
    return rotate_U(rotate_U(rotate_U(cube)))

def rotate_U2(cube):
    return rotate_U(rotate_U(cube))

def rotate_R(cube):
    new_cube = cube[:]
    new_cube[9:18] = rotate_face(cube[9:18])
    temp = [cube[i] for i in [2, 5, 8]]  # Save the edge stickers from the U face
    new_cube[2], new_cube[5], new_cube[8] = cube[38], cube[41], cube[44]  # U to B
    new_cube[38], new_cube[41], new_cube[44] = cube[47], cube[50], cube[53]  # B to D
    new_cube[47], new_cube[50], new_cube[53] = cube[20], cube[23], cube[26]  # D to F
    new_cube[20], new_cube[23], new_cube[26] = temp  # F to U
    return new_cube

def rotate_R_prime(cube):
    for _ in range(3):
        cube = rotate_R(cube)
    return cube

def rotate_R2(cube):
    cube = rotate_R(cube)
    cube = rotate_R(cube)
    return cube

def rotate_F(cube):
    new_cube = cube[:]
    new_cube[0:9] = rotate_face(cube[0:9])
    temp = [cube[i] for i in [6, 7, 8]]  # Save the edge stickers from the U face
    new_cube[6], new_cube[7], new_cube[8] = cube[18], cube[19], cube[20]  # U to L
    new_cube[18], new_cube[19], new_cube[20] = cube[45], cube[46], cube[47]  # L to D
    new_cube[45], new_cube[46], new_cube[47] = cube[27], cube[28], cube[29]  # D to R
    new_cube[27], new_cube[28], new_cube[29] = temp  # R to U
    return new_cube

def rotate_F_prime(cube):
    for _ in range(3):
        cube = rotate_F(cube)
    return cube

def rotate_F2(cube):
    cube = rotate_F(cube)
    cube = rotate_F(cube)
    return cube

def rotate_L(cube):
    new_cube = cube[:]
    new_cube[27:36] = rotate_face(cube[27:36])
    temp = [cube[i] for i in [0, 3, 6]]  # Save the edge stickers from the U face
    new_cube[0], new_cube[3], new_cube[6] = cube[36], cube[39], cube[42]  # U to F
    new_cube[36], new_cube[39], new_cube[42] = cube[45], cube[48], cube[51]  # F to D
    new_cube[45], new_cube[48], new_cube[51] = cube[44], cube[41], cube[38]  # D to B
    new_cube[44], new_cube[41], new_cube[38] = temp  # B to U
    return new_cube

def rotate_L_prime(cube):
    for _ in range(3):
        cube = rotate_L(cube)
    return cube

def rotate_L2(cube):
    cube = rotate_L(cube)
    cube = rotate_L(cube)
    return cube

def rotate_B(cube):
    new_cube = cube[:]
    new_cube[18:27] = rotate_face(cube[18:27])
    temp = [cube[i] for i in [0, 1, 2]]  # Save the edge stickers from the U face
    new_cube[0], new_cube[1], new_cube[2] = cube[29], cube[32], cube[35]  # U to R
    new_cube[29], new_cube[32], new_cube[35] = cube[53], cube[52], cube[51]  # R to D
    new_cube[53], new_cube[52], new_cube[51] = cube[15], cube[12], cube[9]  # D to L
    new_cube[15], new_cube[12], new_cube[9] = temp  # L to U
    return new_cube

def rotate_B_prime(cube):
    for _ in range(3):
        cube = rotate_B(cube)
    return cube

def rotate_B2(cube):
    cube = rotate_B(cube)
    cube = rotate_B(cube)
    return cube

def rotate_D(cube):
    new_cube = cube[:]
    new_cube[45:54] = rotate_face(cube[45:54])
    temp = [cube[i] for i in [20, 23, 26]]  # Save the edge stickers from the F face
    new_cube[20], new_cube[23], new_cube[26] = cube[29], cube[32], cube[35]  # F to R
    new_cube[29], new_cube[32], new_cube[35] = cube[47], cube[50], cube[53]  # R to B
    new_cube[47], new_cube[50], new_cube[53] = cube[42], cube[39], cube[36]  # B to L
    new_cube[42], new_cube[39], new_cube[36] = temp  # L to F
    return new_cube

def rotate_D_prime(cube):
    for _ in range(3):
        cube = rotate_D(cube)
    return cube

def rotate_D2(cube):
    cube = rotate_D(cube)
    cube = rotate_D(cube)
    return cube

all_moves = [
    rotate_U, rotate_U_prime, rotate_U2,
    rotate_R, rotate_R_prime, rotate_R2,
    rotate_F, rotate_F_prime, rotate_F2,
    rotate_L, rotate_L_prime, rotate_L2,
    rotate_B, rotate_B_prime, rotate_B2,
    rotate_D, rotate_D_prime, rotate_D2
]

def is_solved(cube):
    """ Check if the Rubik's Cube is solved. """
    expected = initialize_cube()
    return cube == expected

def generate_pruning_table(all_moves, is_goal_state):
    """ Generate a pruning table for optimizing the search process. """
    initial_state = initialize_cube()
    queue = deque([(initial_state, 0)])
    pruning_table = {}
    visited = set()

    while queue:
        current_state, current_distance = queue.popleft()
        state_id = tuple(current_state)

        if state_id not in visited:
            visited.add(state_id)
            pruning_table[state_id] = current_distance

            for move in all_moves:
                new_state = move(current_state)
                if tuple(new_state) not in visited:
                    queue.append((new_state, current_distance + 1))

    return pruning_table

def heuristic(cube):
    """ Heuristic based on the number of stickers not in the correct position. """
    solved_state = initialize_cube()
    return sum(1 for i in range(54) if cube[i] != solved_state[i])

def astar_solve(cube, all_moves, pruning_table, is_goal_state):
    pq = []
    heapq.heappush(pq, (0, cube, []))  # Initial cost, state, path
    visited = set()
    visited.add(tuple(cube))

    print("Starting solver...")  # Debug: Confirm solver starts
    while pq:
        current_cost, current_cube, path = heapq.heappop(pq)
        print(f"Exploring state with cost {current_cost}, path length {len(path)}")  # Debug: State being explored

        if is_goal_state(current_cube):
            print("Goal state reached!")  # Debug: Goal state check
            return path

        for move in all_moves:
            new_cube = move(current_cube)
            print(f"Applying move {move.__name__}")  # Debug: Move application
            new_state_id = tuple(new_cube)
            if new_state_id not in visited:
                new_cost = current_cost + 1 + heuristic(new_cube)
                visited.add(new_state_id)
                heapq.heappush(pq, (new_cost, new_cube, path + [move.__name__]))
                print(f"Pushing new state with path: {path + [move.__name__]}")  # Debug: New state pushed

    print("No solution found.")
    return []

def print_cube(cube):
    for i in range(0, 54, 9):
        print(' '.join(cube[i:i+9]))

def main():
    solved_cube = initialize_cube()
    scramble_moves = [rotate_U, rotate_R, rotate_F]
    scrambled_cube = apply_moves(solved_cube, scramble_moves)
    print("Scrambled Cube:")
    print_cube(scrambled_cube)

    
    print("Solved Cube:")
    print_cube(solved_cube)

    pruning_table = generate_pruning_table(all_moves, is_solved)
    solution_path = astar_solve(scrambled_cube, all_moves, pruning_table, is_solved)
    print("Solution Moves:")
    print(solution_path)

    final_cube = apply_moves(scrambled_cube, [globals()[move.__name__] for move in solution_path])
    print("Final Cube (should be solved):")
    print_cube(final_cube)

    assert is_solved(final_cube), f"The cube was not solved correctly. Final state: {final_cube}"

if __name__ == "__main__":
    main()
