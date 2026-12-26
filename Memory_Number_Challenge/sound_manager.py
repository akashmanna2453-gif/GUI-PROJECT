import pygame
import os

pygame.mixer.init()

SOUND_FOLDER = os.path.join(
    os.path.dirname(__file__),
    "sounds"
)


def play_music():

    music_path = os.path.join(
        SOUND_FOLDER,
        "background.mp3"
    )

    if os.path.exists(music_path):
        pygame.mixer.music.load(music_path)
        pygame.mixer.music.set_volume(0.35)
        pygame.mixer.music.play(-1)


def stop_music():

    pygame.mixer.music.stop()


def play_sound(filename):

    sound_path = os.path.join(
        SOUND_FOLDER,
        filename
    )

    if os.path.exists(sound_path):
        sound = pygame.mixer.Sound(sound_path)
        sound.set_volume(0.7)
        sound.play()
