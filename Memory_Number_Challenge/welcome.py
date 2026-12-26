from sound_manager import play_sound
import tkinter as tk
from settings import *

class WelcomeScreen:

    def __init__(self, root, start_game, show_instructions):

        self.root = root
        self.start_game = start_game
        self.show_instructions = show_instructions

        self.frame = tk.Frame(root, bg=BACKGROUND_COLOR)
        self.frame.pack(fill="both", expand=True)

        tk.Label(
            self.frame,
            text="🧠",
            font=("Segoe UI", 65),
            bg=BACKGROUND_COLOR,
            fg=PRIMARY_COLOR
        ).pack(pady=(65, 10))

        tk.Label(
            self.frame,
            text=GAME_TITLE,
            font=("Segoe UI", 30, "bold"),
            bg=BACKGROUND_COLOR,
            fg=TEXT_COLOR
        ).pack(pady=10)

        tk.Label(
            self.frame,
            text="TEST YOUR MEMORY. CHALLENGE YOUR BRAIN!",
            font=("Segoe UI", 13),
            bg=BACKGROUND_COLOR,
            fg=SECONDARY_COLOR
        ).pack(pady=10)

        tk.Label(
            self.frame,
            text="ENTER PLAYER NAME",
            font=("Segoe UI", 12, "bold"),
            bg=BACKGROUND_COLOR,
            fg=PRIMARY_COLOR
        ).pack(pady=(30, 10))

        self.name_entry = tk.Entry(
            self.frame,
            font=("Segoe UI", 16),
            justify="center",
            width=25
        )
        self.name_entry.pack(ipady=10)

        tk.Button(
            self.frame,
            text="START GAME  →",
            font=("Segoe UI", 14, "bold"),
            bg=PRIMARY_COLOR,
            fg=BACKGROUND_COLOR,
            relief="flat",
            cursor="hand2",
            command=self.play
        ).pack(pady=20, ipadx=35, ipady=12)

        tk.Button(
            self.frame,
            text="HOW TO PLAY",
            font=("Segoe UI", 12, "bold"),
            bg=CARD_COLOR,
            fg=TEXT_COLOR,
            relief="flat",
            cursor="hand2",
            command=self.show_instructions
        ).pack(pady=5, ipadx=30, ipady=10)

    def play(self):
        play_sound("click.mp3") 
        name = self.name_entry.get().strip()

        if not name:
            self.name_entry.focus_set()
            return

        self.start_game(name)
