import pygame
from .settings import Settings

class Sprite(Settings):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.SPEED = 2
        self.Y_VELOCITY = 0
        self.RECT = pygame.Rect(self.X + 15, self.Y , self.WIDTH - 35, self.HEIGHT)
        self.ON_GROUND = False
        self.CAN_MOVE_RIGHT = True
        self.CAN_MOVE_LEFT = True
        self.DIRECTION = "Right"
        self.MAP_MOVE_COUNTER = 0
        
        self.SPEED_ANIMATION = 0 
        self.NUMBER_IMAGE = 0
        self.CURRENT_ANIMATION = ""
        self.CHICKEN_JUMP = False

    def gravity(self):
        self.Y_VELOCITY += 1
        if self.Y_VELOCITY > 10:
            self.Y_VELOCITY = 10
        self.Y += self.Y_VELOCITY
        self.RECT.y += self.Y_VELOCITY

    def can_move_down(self, block_rect_list):
        for block_rect in block_rect_list:
            if self.RECT.y + self.RECT.height >= block_rect.y and self.RECT.y < block_rect.y:
                if self.RECT.x + self.RECT.width -15 >= block_rect.x and self.RECT.x +15 <= block_rect.x + block_rect.width :
                    self.Y_VELOCITY = 0
                    self.ON_GROUND = True
                    self.Y = block_rect.y - self.HEIGHT
                    self.RECT.y = block_rect.y - self.HEIGHT
                    break
    
    def can_move_up(self, block_rect_list):
        for block_rect in block_rect_list:
            if self.RECT.y <= block_rect.y + block_rect.height and self.RECT.y + self.RECT.height > block_rect.y + block_rect.height:
                if self.RECT.x + self.RECT.width >= block_rect.x and self.RECT.x <= block_rect.x + block_rect.width:
                    self.Y_VELOCITY = 5
                    
                    break

    
            
    def can_move_right(self, block_rect_list):
        for block_rect in block_rect_list:
            if self.RECT.y + self.RECT.height > block_rect.y and self.RECT.y < block_rect.y + block_rect.height:
                if self.RECT.x + self.RECT.width >= block_rect.x and self.RECT.x < block_rect.x:
                    
                    
                    self.CAN_MOVE_RIGHT = False
                    if "chicken" in self.NAME_IMAGE:
                        self.X -= 5
                        self.RECT.x -= 5

                    self.CHICKEN_JUMP = True
                    break
                else:
                    self.CAN_MOVE_RIGHT = True
            else:
                self.CAN_MOVE_RIGHT = True

    def can_move_left(self, block_rect_list):
        for block_rect in block_rect_list:
            if self.RECT.y + self.RECT.height > block_rect.y and self.RECT.y < block_rect.y + block_rect.height:
                if self.RECT.x <= block_rect.width + block_rect.x and self.RECT.x + self.RECT.width > block_rect.x + block_rect.width:
                    self.CAN_MOVE_LEFT = False
                    if "chicken" in self.NAME_IMAGE:
                        self.X += 5
                        self.RECT.x += 5 

                    self.CHICKEN_JUMP = True               
                    break
                else:
                    self.CAN_MOVE_LEFT = True
            else:
                self.CAN_MOVE_LEFT = True
    
    def direction(self):
        if self.DIRECTION == "Right":
            self.load_image(change_direction=False)
        else:
            self.load_image(change_direction=True)

    def animation(self, image_count:int, folder_name:str):
        self.SPEED_ANIMATION += 1
        if self.SPEED_ANIMATION % image_count == 0:
            self.NUMBER_IMAGE += 1
            if self.NUMBER_IMAGE == image_count:
                self.NUMBER_IMAGE = 0
            self.NAME_IMAGE = f"{folder_name}/{self.NUMBER_IMAGE}.png"
            self.direction()

    def blit_rect(self, screen ):
        pygame.draw.rect(screen, (255,0,0), self.RECT, 2)