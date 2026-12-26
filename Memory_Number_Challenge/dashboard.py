import tkinter as tk
from settings import *


class Dashboard:

    def __init__(self, parent, player_name, score, level, highest_score):

        self.frame = tk.Frame(parent, bg=CARD_COLOR)
        self.frame.pack(fill="x", padx=30, pady=15)

        tk.Label(
            self.frame,
            text=f"PLAYER: {player_name}",
            font=(FONT_NAME, 13, "bold"),
            bg=CARD_COLOR,
            fg=TEXT_COLOR
        ).pack(side="left", padx=20, pady=15)

        tk.Label(
            self.frame,
            text=f"SCORE: {score}",
            font=(FONT_NAME, 13, "bold"),
            bg=CARD_COLOR,
            fg=PRIMARY_COLOR
        ).pack(side="left", padx=20)

        tk.Label(
            self.frame,
            text=f"LEVEL: {level}",
            font=(FONT_NAME, 13, "bold"),
            bg=CARD_COLOR,
            fg=TEXT_COLOR
        ).pack(side="left", padx=20)

        tk.Label(
            self.frame,
            text=f"BEST: {highest_score}",
            font=(FONT_NAME, 13, "bold"),
            bg=CARD_COLOR,
            fg=PRIMARY_COLOR
        ).pack(side="right", padx=20)