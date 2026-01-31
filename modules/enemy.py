import pygame
from .sprite import Sprite
from .map import level

class Enemy(Sprite):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.ENEMY_PATH = 1500
        self.MOVED_MAP = 0
        self.RECT = pygame.Rect(self.X, self.Y , self.WIDTH, self.HEIGHT)

    def move(self):
        if self.X >= self.ENEMY_PATH :
            self.DIRECTION  = "Left"
        elif self.X <= 0:
            self.DIRECTION  = "Right"
            

        if self.DIRECTION == "Right" and self.CAN_MOVE_RIGHT:
            self.X += self.SPEED

        elif self.DIRECTION == "Left" and self.CAN_MOVE_LEFT:
            self.X -= self.SPEED
        
        self.RECT.x = self.X - level.MOVE_MAP
        self.animation(4, "chicken/walk")
        

    def jump(self):
        if self.CHICKEN_JUMP == True and self.ON_GROUND:
            self.Y_VELOCITY = -20 
            self.ON_GROUND = False
            self.CHICKEN_JUMP = False

    def blit_image(self, screen):
        screen.blit(self.IMAGE, (self.X - level.MOVE_MAP, self.Y))


enemy = Enemy(
    width= 60, 
    height= 60, 
    name_image="chicken/idle/0.png", 
    x=0, 
    y=450
)

list_enemies = [enemy]
