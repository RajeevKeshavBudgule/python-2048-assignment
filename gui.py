import tkinter as tk
from tkinter import messagebox
from game import initialize_board, add_random_tile, move_left, move_right, move_up, move_down, any_moves_left, reached_target
from copy import deepcopy

CELL_SIZE = 100
PADDING = 10

COLORS = {
    0: "#cdc1b4",
    2: "#eee4da",
    4: "#ede0c8",
    8: "#f2b179",
    16: "#f59563",
    32: "#f67c5f",
    64: "#f65e3b",
    128: "#edcf72",
    256: "#edcc61",
    512: "#edc850",
    1024: "#edc53f",
    2048: "#edc22e",
}

class GameGUI(tk.Frame):
    def __init__(self, master, size=4):
        super().__init__(master)
        self.master = master
        self.size = size
        self.score = 0
        self.board = initialize_board(size)
        self.grid()
        self.master.title('2048 - Python')
        self.create_widgets()
        self.draw_board()
        self.master.bind('<Key>', self.on_key)

    def create_widgets(self):
        top = tk.Frame(self)
        top.pack(pady=5)
        self.score_label = tk.Label(top, text=f"Score: {self.score}", font=("Helvetica", 14))
        self.score_label.pack(side=tk.LEFT, padx=10)
        restart_btn = tk.Button(top, text='Restart', command=self.restart)
        restart_btn.pack(side=tk.LEFT)

        canvas_size = self.size * CELL_SIZE + (self.size+1)*PADDING
        self.canvas = tk.Canvas(self, width=canvas_size, height=canvas_size, bg='#bbada0')
        self.canvas.pack(padx=10, pady=10)

    def restart(self):
        self.score = 0
        self.board = initialize_board(self.size)
        self.draw_board()

    def draw_board(self):
        self.canvas.delete('all')
        n = self.size
        for r in range(n):
            for c in range(n):
                x0 = PADDING + c*(CELL_SIZE+PADDING)
                y0 = PADDING + r*(CELL_SIZE+PADDING)
                x1 = x0 + CELL_SIZE
                y1 = y0 + CELL_SIZE
                value = self.board[r][c]
                color = COLORS.get(value, '#3c3a32')
                self.canvas.create_rectangle(x0, y0, x1, y1, fill=color, outline='')
                if value != 0:
                    font = ('Helvetica', 24, 'bold') if value < 1024 else ('Helvetica', 18, 'bold')
                    self.canvas.create_text((x0+x1)/2, (y0+y1)/2, text=str(value), font=font)

        self.score_label.config(text=f"Score: {self.score}")
        self.master.update_idletasks()

    def on_key(self, event):
        key = event.keysym
        moved = False
        gain = 0
        if key in ('Left', 'a', 'A'):
            newb, gain, changed = move_left(self.board)
            moved = changed
        elif key in ('Right', 'd', 'D'):
            newb, gain, changed = move_right(self.board)
            moved = changed
        elif key in ('Up', 'w', 'W'):
            newb, gain, changed = move_up(self.board)
            moved = changed
        elif key in ('Down', 's', 'S'):
            newb, gain, changed = move_down(self.board)
            moved = changed
        else:
            return

        if moved:
            self.score += gain
            # set board to new and add random tile
            self.board = newb
            self.board = add_random_tile(self.board)
            self.draw_board()
            if reached_target(self.board):
                messagebox.showinfo('2048', f'You reached 2048! Score: {self.score}')
            elif not any_moves_left(self.board):
                messagebox.showinfo('2048', f'No more moves. Game over! Score: {self.score}')
