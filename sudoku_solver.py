import tkinter as tk
from tkinter import messagebox

def is_valid(board, row, col, num):
    if num in board[row]:
        return False
    if num in [board[i][col] for i in range(9)]:
        return False
    box_row, box_col = 3 * (row // 3), 3 * (col // 3)
    for i in range(box_row, box_row + 3):
        for j in range(box_col, box_col + 3):
            if board[i][j] == num:
                return False
    return True

def solve(board):
    for row in range(9):
        for col in range(9):
            if board[row][col] == 0:
                for num in range(1, 10):
                    if is_valid(board, row, col, num):
                        board[row][col] = num
                        if solve(board):
                            return True
                        board[row][col] = 0
                return False
    return True

def get_board():
    board = []
    for i in range(9):
        row = []
        for j in range(9):
            val = cells[i][j].get()
            if val == "" or val == "0":
                row.append(0)
            elif val.isdigit() and 1 <= int(val) <= 9:
                row.append(int(val))
            else:
                messagebox.showerror("Error", f"Invalid value at row {i+1}, col {j+1}")
                return None
        board.append(row)
    return board

def solve_puzzle():
    board = get_board()
    if board is None:
        return
    if solve(board):
        for i in range(9):
            for j in range(9):
                cells[i][j].delete(0, tk.END)
                cells[i][j].insert(0, str(board[i][j]))
                if original[i][j] == 0:
                    cells[i][j].config(fg="#a6e3a1")
        messagebox.showinfo("Solved!", "Sudoku Solved Successfully! 🎉")
    else:
        messagebox.showerror("Error", "No solution exists for this puzzle!")

def clear_board():
    for i in range(9):
        for j in range(9):
            cells[i][j].delete(0, tk.END)
            cells[i][j].config(fg="#cdd6f4")
    original[:] = [[0]*9 for _ in range(9)]

def load_sample():
    sample = [
        [5,3,0,0,7,0,0,0,0],
        [6,0,0,1,9,5,0,0,0],
        [0,9,8,0,0,0,0,6,0],
        [8,0,0,0,6,0,0,0,3],
        [4,0,0,8,0,3,0,0,1],
        [7,0,0,0,2,0,0,0,6],
        [0,6,0,0,0,0,2,8,0],
        [0,0,0,4,1,9,0,0,5],
        [0,0,0,0,8,0,0,7,9]
    ]
    clear_board()
    for i in range(9):
        for j in range(9):
            if sample[i][j] != 0:
                cells[i][j].insert(0, str(sample[i][j]))
                cells[i][j].config(fg="#fab387")
                original[i][j] = sample[i][j]

# Window
window = tk.Tk()
window.title("Sudoku Solver")
window.geometry("420x520")
window.config(bg="#1e1e2e")
window.resizable(False, False)

# Title
tk.Label(window, text="🧩 Sudoku Solver",
         font=("Arial", 16, "bold"),
         bg="#1e1e2e", fg="#cdd6f4").pack(pady=10)

# Grid Frame
grid_frame = tk.Frame(window, bg="#89b4fa", bd=2)
grid_frame.pack(padx=20)

cells = []
original = [[0]*9 for _ in range(9)]

for i in range(9):
    row_cells = []
    for j in range(9):
        bg_color = "#313244" if (i//3 + j//3) % 2 == 0 else "#45475a"
        e = tk.Entry(grid_frame, width=2,
                     font=("Arial", 16, "bold"),
                     justify="center",
                     bg=bg_color, fg="#cdd6f4",
                     insertbackground="#cdd6f4",
                     relief="flat",
                     bd=1)
        padx = (0, 3) if j in [2, 5] else (0, 1)
        pady = (0, 3) if i in [2, 5] else (0, 1)
        e.grid(row=i, column=j, padx=padx, pady=pady,
               ipady=5)
        row_cells.append(e)
    cells.append(row_cells)

# Buttons
btn_frame = tk.Frame(window, bg="#1e1e2e")
btn_frame.pack(pady=15)

tk.Button(btn_frame, text="Sample Puzzle 📋",
          font=("Arial", 11, "bold"),
          bg="#fa87b5", fg="#1e1e2e",
          padx=10, command=load_sample).grid(row=0, column=0, padx=8)

tk.Button(btn_frame, text="Solve ✅",
          font=("Arial", 11, "bold"),
          bg="#e3a1be", fg="#1e1e2e",
          padx=10, command=solve_puzzle).grid(row=0, column=1, padx=8)

tk.Button(btn_frame, text="Clear 🔄",
          font=("Arial", 11, "bold"),
          bg="#f38ba8", fg="#1e1e2e",
          padx=10, command=clear_board).grid(row=0, column=2, padx=8)

# Instructions
tk.Label(window, text="Enter puzzle manually or load Sample, then click Solve!",
         font=("Arial", 9),
         bg="#1e1e2e", fg="#6c7086").pack(pady=5)

window.mainloop() 