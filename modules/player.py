import pygame
from .sprite import Sprite
from .events import keyboard_events
from .path import create_path
from .map import level

class Player(Sprite):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.SPEED = 1 
        self.MAP_SPEED = 3
        self.JUMP_FORCE = 23
        self.HEALTH = 5
        self.KILLS = 0
        self.MAX_HEALTH = 5
        self.MAX_KILLS = 50
        self.HIT_COUNTER = 0
        self.KILLS = 0
        self.COUNT_BOTTLES = 0
        # self.MAX_BOTTLE1 = 100
        # self.BOTTLE1 = 0

    def move(self):
        if keyboard_events(pygame.K_RIGHT) and self.CAN_MOVE_RIGHT:
            self.X += self.SPEED 
            self.RECT.x += self.SPEED
            self.DIRECTION = "Right"
            if self.CURRENT_ANIMATION != "run":
                self.NUMBER_IMAGE = 0
                self.CURRENT_ANIMATION = "run"
            self.animation(image_count= 6, folder_name= "player/run")
        elif keyboard_events(pygame.K_LEFT) and self.CAN_MOVE_LEFT:
            self.X -= self.SPEED
            self.RECT.x -= self.SPEED
            self.DIRECTION = "Left"
            if self.CURRENT_ANIMATION != "run":
                self.NUMBER_IMAGE = 0
                self.CURRENT_ANIMATION = "run"
            self.animation(image_count= 6, folder_name= "player/run")
        else:
            if self.ON_GROUND == True:
                if self.CURRENT_ANIMATION != "Idle":
                    self.NUMBER_IMAGE = 0 
                    self.CURRENT_ANIMATION = "Idle"
                self.animation(image_count=4,folder_name="player/idle")


    def collide_enemy(self, enemy):
        if self.HIT_COUNTER <= 60:
            self.HIT_COUNTER += 1
        
        if self.HIT_COUNTER > 50:
            if self.RECT.y + self.RECT.height > enemy.RECT.y and self.RECT.y < enemy.RECT.y + enemy.RECT.height:
                if self.RECT.x + self.RECT.width >= enemy.RECT.x and self.RECT.x < enemy.RECT.x:
                    self.X -=3 
                    self.RECT.x -=3
                    self.HEALTH -= 1
                    self.HIT_COUNTER = 0

            if self.RECT.y + self.RECT.height > enemy.RECT.y and self.RECT.y < enemy.RECT.y + enemy.RECT.height:
                if self.RECT.x <= enemy.RECT.width + enemy.RECT.x and self.RECT.x + self.RECT.width > enemy.RECT.x + enemy.RECT.width:
                    self.X += 3
                    self.RECT.x += 3
                    self.HEALTH -= 1
                    self.HIT_COUNTER = 0

    def kill_enemy(self, enemy, list_enemies: list):
        if self.RECT.y < enemy.RECT.y and enemy.RECT.y <= self.RECT.y + self.RECT.height and self.RECT.y + self.RECT.height <= enemy.RECT.y + 5:
            if self.RECT.x <= enemy.RECT.x + enemy.RECT.width and self.RECT.x + self.RECT.width >= enemy.RECT.x:
                if self.RECT.colliderect(enemy.RECT):
                    list_enemies.remove(enemy)
                    self.KILLS += 1
                    self.SPEED == 0.1
                    self.MAP_SPEED = 3
    # def return_enemy(self, list_enemies: list, enemy):
    #     if list_enemies == []:
    #         list_enemies.append(enemy)
            
            # enemy.X = 700
            # enemy.Y = 0
            # enemy.RECT.x = 700
            # enemy.RECT.y = 0


    def gravity(self):
        super().gravity()
        if self.ON_GROUND == False and self.Y_VELOCITY > 0:   
            if self.CURRENT_ANIMATION != "gravity":
                self.NUMBER_IMAGE = 0
                self.CURRENT_ANIMATION = "gravity"
            self.animation(image_count=1, folder_name="player/gravity")  
        
    def jump(self):
        if keyboard_events(pygame.K_SPACE) and self.ON_GROUND == True:
            self.Y_VELOCITY = -self.JUMP_FORCE
            self.ON_GROUND = False
            if self.CURRENT_ANIMATION != "jump":
                self.NUMBER_IMAGE = 0
                self.CURRENT_ANIMATION = "jump"
            self.animation(image_count = 1, folder_name = "player/jump")

    def map_exit(self, screen:pygame.Surface):
        if self.RECT.y > screen.get_height():
            self.X = 700
            self.Y = 0
            self.RECT.x = 700 + 15
            self.RECT.y = 0
            self.MAP_MOVE_COUNTER = 0
            
            

    def blit_health(self, screen:pygame.Surface):
        try:
            heart_img = pygame.image.load(create_path("player/heart/heart.png")).convert_alpha()
            HEART_W, HEART_H = 32, 32
            heart_img = pygame.transform.scale(heart_img, (HEART_W, HEART_H))
        except Exception:
            heart_img = None
            HEART_W, HEART_H = 0, 0
        
        if heart_img:
            for i in range(self.MAX_HEALTH):
                if i < max(0, self.HEALTH):
                    x = 20 + i * (HEART_W + 5)
                    y = 20
                    screen.blit(heart_img, (x, y))

    def blit_kills(self, screen:pygame.Surface):
        try:
            kill_img = pygame.image.load(create_path("images/mech.png")).convert_alpha()
            KILLS_W, KILLS_H = 32, 32
            kill_img = pygame.transform.scale(kill_img, (KILLS_W, KILLS_H))
        except Exception:
            kill_img = None
            KILLS_W, KILLS_H = 0, 0
        
        if kill_img:
            for i in range(self.MAX_KILLS):
                if i < max(0, self.KILLS):
                    x = 20 + i * (KILLS_W + 5)
                    y = 70
                    screen.blit(kill_img, (x, y))


    
    

    def move_map(self):         
        if keyboard_events(pygame.K_RIGHT) and self.CAN_MOVE_RIGHT:
            if self.X >=600:
                self.MAP_MOVE_COUNTER += self.MAP_SPEED
                self.SPEED = 1
        elif keyboard_events(pygame.K_LEFT) and self.CAN_MOVE_LEFT:
            self.MAP_MOVE_COUNTER -= self.MAP_SPEED
            if self.MAP_MOVE_COUNTER <= -999:               
                self.MAP_MOVE_COUNTER = -999
                self.SPEED = 5
            else:
                self.SPEED = 1
        return self.MAP_MOVE_COUNTER
    
    def object_collision(self, thing_collision):
        for thing in thing_collision:
            thing_rect = pygame.Rect(thing.x, thing.y, thing.width, thing.height)
            if self.RECT.colliderect(thing_rect):
                level.delete_tile(thing_rect)
                self.COUNT_BOTTLES += 1
                break
        
player = Player(
    width= 100, 
    height= 100, 
    name_image="player/idle/0.png", 
    x=700, 
    y=0
)
# player1 = Player(1, 500, 150, "chihua.jpg", 250, 500)