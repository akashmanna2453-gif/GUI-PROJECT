from sound_manager import play_music, stop_music
import tkinter as tk
from settings import *
from welcome import WelcomeScreen
from game import GameScreen
from game_over import GameOverScreen
from instructions import InstructionsScreen

class MemoryNumberChallenge:

    def __init__(self, root):

        self.root = root
        self.root.title(GAME_TITLE)
        self.root.configure(bg=BACKGROUND_COLOR)
        self.root.attributes("-fullscreen", True)

        self.highest_score = 0
        self.player_name = ""

        self.root.bind("<Escape>", self.exit_game)
        play_music()
        self.show_welcome()

    def clear_screen(self):

        for widget in self.root.winfo_children():
            widget.destroy()

    def show_welcome(self):

        self.clear_screen()

        WelcomeScreen(
            self.root,
            self.start_game,
            self.show_instructions
        )

    def show_instructions(self):

        self.clear_screen()

        InstructionsScreen(
            self.root,
            self.show_welcome
        )

    def start_game(self, player_name):

        self.player_name = player_name
        self.clear_screen()

        GameScreen(
            self.root,
            self.player_name,
            self.show_game_over
        )

    def show_game_over(self, score, level, correct_number):

        self.highest_score = max(self.highest_score, score)
        self.clear_screen()

        GameOverScreen(
            self.root,
            self.player_name,
            score,
            level,
            correct_number,
            self.highest_score,
            self.restart_game
        )

    def restart_game(self):

        self.start_game(self.player_name)

    def exit_game(self, event=None):

        stop_music()
        self.root.destroy()


if __name__ == "__main__":

    root = tk.Tk()
    app = MemoryNumberChallenge(root)
    root.mainloop()
