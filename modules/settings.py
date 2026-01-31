import pygame
from .path import create_path

class Settings:
    def __init__(self, width:int, height:int, name_image:str, x:int, y:int):
        self.WIDTH = width
        self.HEIGHT = height
        self.NAME_IMAGE = name_image
        self.X = x
        self.Y = y
        #вызываем метод 
        self.load_image()
    def load_image(self, change_direction=False):
        self.IMAGE = pygame.image.load(create_path(f"{self.NAME_IMAGE}"))
        self.IMAGE = pygame.transform.scale(self.IMAGE,(self.WIDTH, self.HEIGHT))
        self.IMAGE = pygame.transform.flip(self.IMAGE, change_direction, False)
    def blit_image(self, screen):
        screen.blit(self.IMAGE, (self.X, self.Y))
