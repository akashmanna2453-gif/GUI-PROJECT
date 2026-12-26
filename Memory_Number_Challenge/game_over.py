import tkinter as tk
from settings import *  

class GameOverScreen:

    def __init__(self, parent, player_name, score, level, correct_number, highest_score, restart_callback):

        self.frame = tk.Frame(parent, bg=BACKGROUND_COLOR)
        self.frame.pack(fill="both", expand=True)

        if score > highest_score:
            highest_score = score

        tk.Label(
            self.frame,
            text="GAME OVER!",
            font=(FONT_NAME, 42, "bold"),
            bg=BACKGROUND_COLOR,
            fg="#FF5252"
        ).pack(pady=35)

        tk.Label(
            self.frame,
            text=f"Well played, {player_name}!",
            font=(FONT_NAME, 22, "bold"),
            bg=BACKGROUND_COLOR,
            fg=TEXT_COLOR
        ).pack(pady=10)

        tk.Label(
            self.frame,
            text=f"Correct Number: {correct_number}",
            font=(FONT_NAME, 18),
            bg=BACKGROUND_COLOR,
            fg=PRIMARY_COLOR
        ).pack(pady=15)

        tk.Label(
            self.frame,
            text=f"FINAL SCORE: {score}",
            font=(FONT_NAME, 25, "bold"),
            bg=BACKGROUND_COLOR,
            fg=TEXT_COLOR
        ).pack(pady=15)

        tk.Label(
            self.frame,
            text=f"HIGHEST LEVEL: {level}",
            font=(FONT_NAME, 18),
            bg=BACKGROUND_COLOR,
            fg=SECONDARY_COLOR
        ).pack(pady=10)

        tk.Label(
            self.frame,
            text=f"HIGHEST SCORE: {highest_score}",
            font=(FONT_NAME, 18, "bold"),
            bg=BACKGROUND_COLOR,
            fg=PRIMARY_COLOR
        ).pack(pady=10)

        tk.Button(
            self.frame,
            text="PLAY AGAIN",
            font=(FONT_NAME, 15, "bold"),
            bg=PRIMARY_COLOR,
            fg=BACKGROUND_COLOR,
            relief="flat",
            cursor="hand2",
            command=restart_callback
        ).pack(pady=30, ipadx=35, ipady=12)