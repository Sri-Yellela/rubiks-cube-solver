from collections import deque
import copy

class Edge:
    def __init__(self, position, orientation):
        self.position = position
        self.orientation = orientation

class Corner:
    def __init__(self, position, orientation):
        self.position = position
        self.orientation = orientation

class Cube:
    def __init__(self):
        self.faces = {
            'U': [['w']*3 for _ in range(3)],
            'D': [['y']*3 for _ in range(3)],
            'F': [['r']*3 for _ in range(3)],
            'B': [['o']*3 for _ in range(3)],
            'L': [['g']*3 for _ in range(3)],
            'R': [['b']*3 for _ in range(3)]
        }
        self.edges = [Edge(i, 0) for i in range(12)]
        self.corners = [Corner(i, 0) for i in range(8)]

    def __str__(self):
        result = []
        for face in ['U', 'D', 'F', 'B', 'L', 'R']:
            result.append(f"{face}:\n" + '\n'.join([' '.join(row) for row in self.faces[face]]))
        return "\n".join(result)

    def perform_move(self, move):
        face = move[0]
        clockwise = True  # Assume clockwise by default
        if len(move) > 1:
            clockwise = (move[1] != "'")
        self.rotate_side(face, clockwise)

    def rotate_side(self, face, clockwise=True):
        neighbor_map = {
            'U': ['F', 'R', 'B', 'L'],
            'D': ['F', 'L', 'B', 'R'],
            'F': ['U', 'R', 'D', 'L'],
            'B': ['U', 'L', 'D', 'R'],
            'L': ['U', 'F', 'D', 'B'],
            'R': ['U', 'B', 'D', 'F']
        }
        edges = [(0, i) for i in range(3)] if face in 'UD' else \
                [(i, 0) for i in range(3)] if face in 'LR' else \
                [(2, i) for i in range(3)]
        affected_faces = neighbor_map[face]
        strips = [[self.faces[f][row][col] for row, col in edges] for f in affected_faces]

        num_rotations = 1 if clockwise else 3
        for _ in range(num_rotations):
            strips = strips[-1:] + strips[:-1]

        for i, f in enumerate(affected_faces):
            for j, (row, col) in enumerate(edges):
                self.faces[f][row][col] = strips[i][j]

        self.rotate_face(face, clockwise)

    def rotate_face(self, face, clockwise=True):
        if clockwise:
            self.faces[face] = [list(x) for x in zip(*self.faces[face][::-1])]
        else:
            self.faces[face] = [list(x) for x in zip(*self.faces[face])][::-1]

class CubeSubproblems:
    def __init__(self, cube):
        self.cube = cube
        self.corner_orientation = self.get_corner_orientation()
        self.edge_orientation = self.get_edge_orientation()

    def get_corner_orientation(self):
        orientation = 0
        for i, corner in enumerate(self.cube.corners):
            orientation |= (corner.orientation << (2 * i))
        return orientation

    def get_edge_orientation(self):
        orientation = 0
        for i, edge in enumerate(self.cube.edges):
            orientation |= (edge.orientation << i)
        return orientation

def heuristic(cube):
    solved_state = {'U': 'w', 'D': 'y', 'F': 'r', 'B': 'o', 'L': 'g', 'R': 'b'}
    misaligned_count = 0
    for face in cube.faces:
        face_color = solved_state[face]
        for row in cube.faces[face]:
            for color in row:
                if color != face_color:
                    misaligned_count += 1
    return misaligned_count

def apply_move(cube, move):
    new_cube = copy.deepcopy(cube)
    new_cube.perform_move(move)
    return new_cube

def create_pruning_table(cube, move_set, solve_function, heuristic, max_depth=5):
    queue = deque([(cube, heuristic(cube), 0)])
    pruning_table = {heuristic(cube): 0}

    while queue:
        current_cube, h_val, depth = queue.popleft()
        if depth >= max_depth:
            continue

        for move in move_set:
            new_cube = solve_function(current_cube, move)
            new_h = heuristic(new_cube)
            if new_h not in pruning_table:
                pruning_table[new_h] = depth + 1
                queue.append((new_cube, new_h, depth + 1))

    return pruning_table

def ida_star(cube, heuristic, move_set):
    threshold = heuristic(cube)
    path = []
    while True:
        print(f"Trying with threshold: {threshold}")
        result = ida_search(cube, 0, threshold, path, heuristic, move_set)
        if isinstance(result, list):  # Solution found
            return result
        if result == float('inf'):  # No solution possible within any threshold
            print("No solution possible within current thresholds")
            return []
        threshold = result  # Update threshold for the next iteration

def ida_search(cube, g, threshold, path, heuristic, move_set):
    h = heuristic(cube)
    f = g + h
    if f > threshold:
        print(f"Depth {g}: f={f} exceeds threshold {threshold}, backtracking...")
        return f
    if h == 0:
        print(f"Solution found at depth {g} with path: {path}")
        return path  # Solution found

    min_threshold = float('inf')
    for move in move_set:
        new_cube = apply_move(cube, move)
        path.append(move)
        print(f"Trying move {move} at depth {g+1}, path now: {path}")
        temp = ida_search(new_cube, g + 1, threshold, path, heuristic, move_set)
        if isinstance(temp, list):
            return temp
        if temp < min_threshold:
            min_threshold = temp
        path.pop()

    return min_threshold

import random

def scramble_cube(cube, num_moves=20):
    moves = ['U', "U'", 'D', "D'", 'F', "F'", 'B', "B'", 'L', "L'", 'R', "R'"]
    for _ in range(num_moves):
        move = random.choice(moves)
        cube.perform_move(move)

if __name__ == "__main__":
    cube = Cube()
    scramble_cube(cube, 20)  # Scramble the cube with 20 random moves
    print("Scrambled Cube State:")
    print(cube)

    heuristic_value = heuristic(cube)
    print("Initial Heuristic:", heuristic_value)

    move_set = ['U', "U'", 'D', "D'", 'F', "F'", 'B', "B'", 'L', "L'", 'R', "R'"]
    pruning_table = create_pruning_table(cube, move_set, lambda c, m: apply_move(c, m), heuristic)
    solution = ida_star(cube, heuristic, move_set)
    print("Solution Moves:", solution)
