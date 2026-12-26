from sound_manager import play_sound
import tkinter as tk
import random
from settings import *

class GameScreen:

    def __init__(self, parent, player_name, game_over):
        self.parent = parent
        self.player_name = player_name
        self.game_over = game_over

        self.score = 0
        self.level = 1
        self.digits = INITIAL_DIGITS
        self.display_time = INITIAL_DISPLAY_TIME

        self.frame = tk.Frame(parent, bg=BACKGROUND_COLOR)
        self.frame.pack(fill="both", expand=True)

        self.create_dashboard()
        self.create_game_area()

        self.start_round()

    def create_dashboard(self):

        dashboard = tk.Frame(self.frame, bg=CARD_COLOR)
        dashboard.pack(fill="x", padx=30, pady=20)

        self.player_label = tk.Label(
            dashboard, text=f"PLAYER: {self.player_name}",
            font=(FONT_NAME, 14, "bold"),
            bg=CARD_COLOR, fg=TEXT_COLOR
        )
        self.player_label.pack(side="left", padx=25, pady=20)

        self.score_label = tk.Label(
            dashboard, text="SCORE: 0",
            font=(FONT_NAME, 14, "bold"),
            bg=CARD_COLOR, fg=PRIMARY_COLOR
        )
        self.score_label.pack(side="right", padx=25)

        self.level_label = tk.Label(
            dashboard, text="LEVEL: 1",
            font=(FONT_NAME, 14, "bold"),
            bg=CARD_COLOR, fg=TEXT_COLOR
        )
        self.level_label.pack(side="right", padx=25)

    def create_game_area(self):

        self.number_label = tk.Label(
            self.frame,
            text="GET READY!",
            font=(FONT_NAME, 55, "bold"),
            bg=BACKGROUND_COLOR,
            fg=PRIMARY_COLOR
        )
        self.number_label.pack(expand=True)

        self.entry = tk.Entry(
            self.frame,
            font=(FONT_NAME, 22),
            justify="center",
            width=20
        )

        self.submit_button = tk.Button(
            self.frame,
            text="SUBMIT ANSWER",
            font=(FONT_NAME, 14, "bold"),
            bg=PRIMARY_COLOR,
            fg=BACKGROUND_COLOR,
            relief="flat",
            command=self.check_answer
        )

        self.status_label = tk.Label(
            self.frame,
            text="",
            font=(FONT_NAME, 14),
            bg=BACKGROUND_COLOR,
            fg=TEXT_COLOR
        )
        self.status_label.pack(pady=20)

    def start_round(self):

        self.entry.pack_forget()
        self.submit_button.pack_forget()

        self.number = str(
            random.randint(
                10 ** (self.digits - 1),
                (10 ** self.digits) - 1
            )
        )

        self.number_label.config(text="MEMORIZE THIS NUMBER!")

        self.frame.after(1000, self.show_number)

    def show_number(self):

        self.number_label.config(text=self.number)

        self.frame.after(
            int(self.display_time * 1000),
            self.hide_number
        )

    def hide_number(self):

        self.number_label.config(text="ENTER THE NUMBER")

        self.entry.delete(0, tk.END)
        self.entry.pack(pady=15)

        self.submit_button.pack(pady=15, ipadx=30, ipady=10)

        self.entry.focus_set()

    def check_answer(self):

        answer = self.entry.get().strip()

        if answer == self.number:
            play_sound("correct.mp3")    
            self.score += POINTS_PER_ROUND
            self.level += 1
            self.digits += 1

            self.score_label.config(
                text=f"SCORE: {self.score}"
            )

            self.level_label.config(
                text=f"LEVEL: {self.level}"
            )

            self.status_label.config(
                text="CORRECT! +10 POINTS",
                fg="#00E676"
            )

            self.display_time = max(
                MIN_DISPLAY_TIME,
                self.display_time - 0.5
            )

            self.frame.after(1000, self.start_round)

        else:

            play_sound("wrong.mp3")

            self.game_over(self.score, self.level - 1, self.number)