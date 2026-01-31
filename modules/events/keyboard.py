import pygame
def keyboard_events(key):
    event = pygame.key.get_pressed()
    if event[key]:
        return True



