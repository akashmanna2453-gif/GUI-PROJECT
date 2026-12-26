import tkinter as tk
from settings import *

class InstructionsScreen:

    def __init__(self, parent, back_callback):
        self.frame = tk.Frame(parent, bg=BACKGROUND_COLOR)
        self.frame.pack(fill="both", expand=True)

        tk.Label(
            self.frame,
            text="HOW TO PLAY",
            font=(FONT_NAME, 30, "bold"),
            bg=BACKGROUND_COLOR,
            fg=PRIMARY_COLOR
        ).pack(pady=50)

        instructions = [
            "1. A number will appear on your screen.",
            "2. Remember the number before it disappears.",
            "3. Enter the remembered number.",
            "4. Correct answer earns 10 points.",
            "5. Each round increases the difficulty.",
            "6. One wrong answer ends the game."
        ]

        for item in instructions:
            tk.Label(
                self.frame,
                text=item,
                font=(FONT_NAME, 16),
                bg=BACKGROUND_COLOR,
                fg=TEXT_COLOR
            ).pack(pady=12)

        tk.Button(
            self.frame,
            text="← BACK",
            font=(FONT_NAME, 13, "bold"),
            bg=PRIMARY_COLOR,
            fg=BACKGROUND_COLOR,
            relief="flat",
            cursor="hand2",
            command=back_callback
        ).pack(pady=35, ipadx=30, ipady=10)