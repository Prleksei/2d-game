import pygame
import random
from .events import quit_game
from .app import screen
from .player import player
from .map import level
from .app import FPS, clock
from .music import music
from .enemy import list_enemies
from .fonts import life_font, bottle_font

randomx = random.randint(1, 1000)
randomy = random.randint(200, 450)
pygame.init()

def mainloop():
    music.load_music()
    music.play_music()
    
    game = True
    while game:
        for event in pygame.event.get():
            if quit_game(event):
                game = False

        screen.fill((153,60,112))
        level.blit_cells(screen, player.move_map())
        level.blit_object_collision(screen=screen)

        if player.HEALTH > 0:
            player.blit_image(screen)
            player.can_move_down(level.create_collision())
            player.can_move_right(level.create_collision())
            player.can_move_left(level.create_collision())
            player.can_move_up(level.create_collision())
            player.move()
            player.jump()
            player.gravity()
            player.direction()
            player.move_map()
            player.map_exit(screen)
        for enemy in list_enemies:
            player.kill_enemy(enemy, list_enemies)

        if list_enemies == [enemy]:
            enemy.blit_image(screen)



            enemy.gravity()
            enemy.move()
            enemy.direction()
            enemy.can_move_down(level.create_collision())
            enemy.can_move_right(level.create_collision())
            enemy.can_move_left(level.create_collision())
            enemy.can_move_up(level.create_collision())
            enemy.jump()
            player.collide_enemy(enemy)
        
        player.blit_health(screen)
        player.blit_kills(screen)
        player.object_collision(level.create_object_collision())

        bottle_text = bottle_font.render(f"Bottles amount: {player.COUNT_BOTTLES}", True, (10, 10, 10))
        screen.blit(bottle_text, (10,110))
     



     
      
       
        if player.HEALTH == 0:
                health = life_font.render("Ви померли. Для того, щоб вийти з гри - натисніть R", True, (10, 10, 10))
                screen.blit(health, (250, 400))
                # player.blit_image == False
            
        # screen.blit(kill_list, (20, 120))
        pygame.display.update()
        clock.tick(FPS)
        
    