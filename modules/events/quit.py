import pygame
from .keyboard import keyboard_events
def quit_game(event):
    if event.type == pygame.QUIT or keyboard_events(pygame.K_r):
        return True
    


    

