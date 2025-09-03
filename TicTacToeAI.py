import tkinter as tk
from tkinter import messagebox
import random

class TicTacToeAI:
    def __init__(self, root):
        self.root = root
        self.root.title("Tic Tac Toe (vs Computer)")
        self.current_player = "X"
        self.difficulty = tk.StringVar(value="Easy")
        self.buttons = [[None for _ in range(3)] for _ in range(3)]

        # Scores
        self.player_score = 0
        self.computer_score = 0
        self.draws = 0

        self.create_controls()
        self.create_canvas()
        self.create_board()
        self.create_scoreboard()

    def create_controls(self):
        frame = tk.Frame(self.root)
        frame.grid(row=0, column=0, columnspan=3, pady=10)

        tk.Label(frame, text="Select Difficulty:", font=("Arial", 12)).pack(side=tk.LEFT, padx=5)
        dropdown = tk.OptionMenu(frame, self.difficulty, "Easy", "Hard")
        dropdown.pack(side=tk.LEFT, padx=5)

        reset_btn = tk.Button(frame, text="Reset Board", font=("Arial", 12), command=self.reset_game)
        reset_btn.pack(side=tk.LEFT, padx=5)

        reset_score_btn = tk.Button(frame, text="Reset Scores", font=("Arial", 12), command=self.reset_scores)
        reset_score_btn.pack(side=tk.LEFT, padx=5)

    def create_canvas(self):
        self.canvas = tk.Canvas(self.root, width=300, height=300, bg="white")
        self.canvas.grid(row=1, column=0, columnspan=3)

        # Draw grid lines
        self.canvas.create_line(100, 0, 100, 300, width=3)
        self.canvas.create_line(200, 0, 200, 300, width=3)
        self.canvas.create_line(0, 100, 300, 100, width=3)
        self.canvas.create_line(0, 200, 300, 200, width=3)

    def create_board(self):
        for i in range(3):
            for j in range(3):
                button = tk.Button(self.root, text="", font=("Arial", 24), width=3, height=1,
                                   command=lambda row=i, col=j: self.player_move(row, col))
                button.place(x=j*100+15, y=i*100+55, width=85, height=85)
                self.buttons[i][j] = button

    def create_scoreboard(self):
        self.score_label = tk.Label(
            self.root,
            text=f"Player: {self.player_score}   Computer: {self.computer_score}   Draws: {self.draws}",
            font=("Arial", 14, "bold"),
            fg="blue"
        )
        self.score_label.grid(row=2, column=0, columnspan=3, pady=10)

    def update_scoreboard(self):
        self.score_label.config(
            text=f"Player: {self.player_score}   Computer: {self.computer_score}   Draws: {self.draws}"
        )

    def player_move(self, row, col):
        button = self.buttons[row][col]
        if button["text"] == "":
            button["text"] = "X"
            if self.check_winner("X"):
                self.player_score += 1
                messagebox.showinfo("Game Over", "You Win!")
                self.reset_game()
                return
            elif self.is_draw():
                self.draws += 1
                messagebox.showinfo("Game Over", "It's a Draw!")
                self.reset_game()
                return
            self.computer_move()

    def computer_move(self):
        if self.difficulty.get() == "Easy":
            self.random_move()
        else:
            self.minimax_move()

        if self.check_winner("O"):
            self.computer_score += 1
            messagebox.showinfo("Game Over", "Computer Wins!")
            self.reset_game()
        elif self.is_draw():
            self.draws += 1
            messagebox.showinfo("Game Over", "It's a Draw!")
            self.reset_game()

    def random_move(self):
        available_moves = [(i, j) for i in range(3) for j in range(3) if self.buttons[i][j]["text"] == ""]
        if available_moves:
            row, col = random.choice(available_moves)
            self.buttons[row][col]["text"] = "O"

    def minimax_move(self):
        best_score = -float("inf")
        best_move = None
        for i in range(3):
            for j in range(3):
                if self.buttons[i][j]["text"] == "":
                    self.buttons[i][j]["text"] = "O"
                    score = self.minimax(False)
                    self.buttons[i][j]["text"] = ""
                    if score > best_score:
                        best_score = score
                        best_move = (i, j)
        if best_move:
            self.buttons[best_move[0]][best_move[1]]["text"] = "O"

    def minimax(self, is_maximizing):
        if self.check_winner("O"):
            return 1
        elif self.check_winner("X"):
            return -1
        elif self.is_draw():
            return 0

        if is_maximizing:
            best_score = -float("inf")
            for i in range(3):
                for j in range(3):
                    if self.buttons[i][j]["text"] == "":
                        self.buttons[i][j]["text"] = "O"
                        score = self.minimax(False)
                        self.buttons[i][j]["text"] = ""
                        best_score = max(score, best_score)
            return best_score
        else:
            best_score = float("inf")
            for i in range(3):
                for j in range(3):
                    if self.buttons[i][j]["text"] == "":
                        self.buttons[i][j]["text"] = "X"
                        score = self.minimax(True)
                        self.buttons[i][j]["text"] = ""
                        best_score = min(score, best_score)
            return best_score

    def check_winner(self, player):
        for row in self.buttons:
            if row[0]["text"] == row[1]["text"] == row[2]["text"] == player:
                return True
        for col in range(3):
            if self.buttons[0][col]["text"] == self.buttons[1][col]["text"] == self.buttons[2][col]["text"] == player:
                return True
        if self.buttons[0][0]["text"] == self.buttons[1][1]["text"] == self.buttons[2][2]["text"] == player:
            return True
        if self.buttons[0][2]["text"] == self.buttons[1][1]["text"] == self.buttons[2][0]["text"] == player:
            return True
        return False

    def is_draw(self):
        for row in self.buttons:
            for button in row:
                if button["text"] == "":
                    return False
        return True

    def reset_game(self):
        for row in self.buttons:
            for button in row:
                button["text"] = ""
        self.update_scoreboard()

    def reset_scores(self):
        self.player_score = 0
        self.computer_score = 0
        self.draws = 0
        self.update_scoreboard()

if __name__ == "__main__":
    root = tk.Tk()
    root.geometry("320x400")
    game = TicTacToeAI(root)
    root.mainloop()
