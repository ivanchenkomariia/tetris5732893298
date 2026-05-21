import tkinter as tk
import random


class Tetromino:
    SHAPES = {
        "O": ([(0, 0), (0, 1), (1, 0), (1, 1)], "yellow"),
        "I": ([(0, 0), (0, 1), (0, 2), (0, 3)], "cyan"),
        "T": ([(0, 1), (1, 0), (1, 1), (1, 2)], "purple"),
        "L": ([(0, 0), (1, 0), (2, 0), (2, 1)], "orange"),
        "J": ([(0, 1), (1, 1), (2, 1), (2, 0)], "blue"),
        "S": ([(0, 1), (0, 2), (1, 0), (1, 1)], "green"),
        "Z": ([(0, 0), (0, 1), (1, 1), (1, 2)], "red")
    }

    def __init__(self, row, col):
        shape = random.choice(list(self.SHAPES.values()))
        self.coords = [list(c) for c in shape[0]]
        self.color = shape[1]
        self.row = row
        self.col = col

    def get_blocks(self):
        return [(self.row + r, self.col + c) for r, c in self.coords]

    def move(self, dr, dc):
        self.row += dr
        self.col += dc

    def rotate(self):
        rotated = [[c, -r] for r, c in self.coords]

        min_r = min(r for r, c in rotated)
        min_c = min(c for r, c in rotated)

        self.coords = [[r - min_r, c - min_c] for r, c in rotated]


class TetrisGame:
    ROWS = 20
    COLS = 10
    CELL = 30
    SPEED = 500

    def __init__(self, root):
        self.root = root
        self.root.title("Tetris - team project")

        self.canvas = tk.Canvas(
            root,
            width=self.COLS * self.CELL,
            height=self.ROWS * self.CELL,
            bg="black"
        )
        self.canvas.pack()

        self.score = 0
        self.label = tk.Label(root, text="Score: 0")
        self.label.pack()

        self.grid = [[None for _ in range(self.COLS)] for _ in range(self.ROWS)]

        self.game_over = False
        self.piece = self.new_piece()

        root.bind("<Left>", lambda e: self.move(0, -1))
        root.bind("<Right>", lambda e: self.move(0, 1))
        root.bind("<Up>", lambda e: self.rotate())
        root.bind("<Down>", lambda e: self.drop_fast())

        self.update()

    def new_piece(self):
        p = Tetromino(0, self.COLS // 2 - 2)
        if not self.valid(p):
            self.game_over = True
        return p

    def valid(self, piece):
        for r, c in piece.get_blocks():
            if c < 0 or c >= self.COLS:
                return False
            if r >= self.ROWS:
                return False
            if r >= 0 and self.grid[r][c]:
                return False
        return True

    def move(self, dr, dc):
        if self.game_over:
            return

        self.piece.move(dr, dc)
        if not self.valid(self.piece):
            self.piece.move(-dr, -dc)

        self.draw()

    def rotate(self):
        old = self.piece.coords[:]
        self.piece.rotate()

        if not self.valid(self.piece):
            self.piece.coords = old

        self.draw()

    def drop(self):
        self.piece.move(1, 0)

        if not self.valid(self.piece):
            self.piece.move(-1, 0)
            self.lock_piece()

    def drop_fast(self):
        while True:
            self.piece.move(1, 0)
            if not self.valid(self.piece):
                self.piece.move(-1, 0)
                break
        self.lock_piece()

    def lock_piece(self):
        for r, c in self.piece.get_blocks():
            self.grid[r][c] = self.piece.color

        self.clear_lines()
        self.piece = self.new_piece()

    def clear_lines(self):
        new_grid = []

        removed = 0

        for row in self.grid:
            if all(row):
                removed += 1
            else:
                new_grid.append(row)

        for _ in range(removed):
            new_grid.insert(0, [None] * self.COLS)

        self.grid = new_grid
        self.score += removed * 100
        self.label.config(text=f"Score: {self.score}")

    def draw(self):
        self.canvas.delete("all")

        for r in range(self.ROWS):
            for c in range(self.COLS):
                x1 = c * self.CELL
                y1 = r * self.CELL
                x2 = x1 + self.CELL
                y2 = y1 + self.CELL

                self.canvas.create_rectangle(x1, y1, x2, y2, outline="gray20")

                if self.grid[r][c]:
                    self.canvas.create_rectangle(
                        x1, y1, x2, y2,
                        fill=self.grid[r][c]
                    )

        if not self.game_over:
            for r, c in self.piece.get_blocks():
                x1 = c * self.CELL
                y1 = r * self.CELL
                x2 = x1 + self.CELL
                y2 = y1 + self.CELL

                self.canvas.create_rectangle(
                    x1, y1, x2, y2,
                    fill=self.piece.color
                )
        else:
            self.canvas.create_text(
                150, 300,
                text="GAME OVER",
                fill="white",
                font=("Arial", 24)
            )

    def update(self):
        if not self.game_over:
            self.drop()
            self.draw()
            self.root.after(self.SPEED, self.update)


if __name__ == "__main__":
    root = tk.Tk()
    game = TetrisGame(root)
    root.mainloop()