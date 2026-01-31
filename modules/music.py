from .path import create_path
import pygame
class Music():
    def __init__(self, volume: float, repeat: int, name: str):
        self.VOLUME  =volume 
        self.REPEAT = repeat
        self.NAME = name
    def load_music(self):
        self.PATH = create_path(self.NAME)
        pygame.mixer.music.load(self.PATH)
        pygame.mixer.music.set_volume(self.VOLUME)
    def unload_music(self):
        pygame.mixer.music.unload()
    def play_music(self):
        pygame.mixer.music.play(loops = self.REPEAT)
    def stop_music(self):
        pygame.mixer.music.stop()

music = Music(volume = 0.1, repeat = -1, name = "music/time_for_adventure.mp3" )


    