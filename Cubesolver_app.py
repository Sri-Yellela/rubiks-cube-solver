# Sri Yellela
# CS 5800 Algorithms
# Summer 2024
# 
import tkinter as tk
from tkinter import messagebox
from cube_model import Cube, scramble_cube, heuristic, ida_star  # Ensure this import is correct

class CubeSolverApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Rubik's Cube Solver")
        self.geometry("800x600")
        
        self.cube = Cube()

        # Cube display
        self.cube_display = tk.Label(self, text=str(self.cube), font=("Courier", 12))
        self.cube_display.pack(pady=20)
        
        # Scramble button
        self.scramble_button = tk.Button(self, text="Scramble Cube", command=self.scramble_cube)
        self.scramble_button.pack(pady=10)
        
        # Solve button
        self.solve_button = tk.Button(self, text="Solve Cube", command=self.solve_cube)
        self.solve_button.pack(pady=10)
        
        # Heuristic value display
        self.heuristic_label = tk.Label(self, text=f"Heuristic Value: {heuristic(self.cube)}", font=("Courier", 12))
        self.heuristic_label.pack(pady=20)

    def scramble_cube(self):
        scramble_cube(self.cube, 20)
        self.update_display()

    def solve_cube(self):
        move_set = ['U', "U'", 'D', "D'", 'F', "F'", 'B', "B'", 'L', "L'", 'R', "R'"]
        solution = ida_star(self.cube, heuristic, move_set)
        if isinstance(solution, list):
            messagebox.showinfo("Solution Found", "Solution Moves: " + ' '.join(solution))
        else:
            messagebox.showinfo("No Solution", "No solution was found within the depth limits.")
        self.update_display()

    def update_display(self):
        self.cube_display['text'] = str(self.cube)
        self.heuristic_label['text'] = f"Heuristic Value: {heuristic(self.cube)}"

if __name__ == "__main__":
    app = CubeSolverApp()
    app.mainloop()
