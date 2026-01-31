import pytmx, pygame
from .path import create_path

class Map:
    def __init__(self,file_name:str, pixel_size: int):
        self.TILEMAP = pytmx.load_pygame(create_path(f"tilemap/{file_name}"))
        # УКАЗЫВАЕМ РАЗМЕРЫ ТАЙЛОВ 
        self.WIDTH = pixel_size
        self.HEIGHT = pixel_size
        # оригинальные размеры тайлов (при создание)
        self.ORIGINAL_WIDTH = self.TILEMAP.tilewidth
        self.ORIGINAL_HEIGHT = self.TILEMAP.tileheight
        # находим насколько надо умножить оригинальные тайлы чтобы получить желаемый размер (для колизии)
        self.SCALE = pixel_size / self.ORIGINAL_WIDTH
        # перемещаем камеру чтоб увидеть тайлы 
        self.camera_x = -1000
        self.camera_y = -1200
        self.MOVE_MAP = 0

    def blit_cells(self, screen: pygame.Surface, move: int):
        self.LAYERS = self.TILEMAP.visible_tile_layers 
    
        for layer_id in self.LAYERS:
            layer = self.TILEMAP.layers[layer_id]
            for x, y, cell_id in layer:
                if cell_id:
                    cell_image = self.TILEMAP.get_tile_image_by_gid(cell_id)
                    if cell_image:
                        self.MOVE_MAP = move
                        # увеличиваем оригинальные тайлы до желаемого размера 
                        cell_image = pygame.transform.scale(
                            cell_image,
                            (self.WIDTH, self.HEIGHT)
                        )
                        screen.blit(cell_image, (x * self.WIDTH + self.camera_x - self.MOVE_MAP, y * self.HEIGHT + self.camera_y))




    def blit_collision(self,screen): 
        self.COLLISION = self.TILEMAP.get_layer_by_name("ground_collision")
        for collision_block in self.COLLISION:
            # все умножаем на тот найденый коефициент чтоб колизия соответствовала размеру тайла 
            block_rect = pygame.Rect(
                collision_block.x * self.SCALE + self.camera_x - self.MOVE_MAP,
                collision_block.y * self.SCALE + self.camera_y,
                collision_block.width * self.SCALE,
                collision_block.height * self.SCALE
)
            pygame.draw.rect(screen, (0,255,0), block_rect,2)

    def create_collision(self):
        self.COLLISION = self.TILEMAP.get_layer_by_name("ground_collision")
        rect_list = []
        for collision_block in self.COLLISION:
            block_rect = pygame.Rect(
                collision_block.x * self.SCALE + self.camera_x - self.MOVE_MAP,
                collision_block.y * self.SCALE + self.camera_y,
                collision_block.width * self.SCALE,
                collision_block.height * self.SCALE
)
            rect_list.append(block_rect)
        return rect_list
    

    def create_object_collision(self):
        layer = self.TILEMAP.get_layer_by_name("bottle_collision")
        thing_collision = []
        for obj in layer:
            thing_rect = pygame.Rect(
                obj.x * self.SCALE + self.camera_x - self.MOVE_MAP,
                obj.y * self.SCALE + self.camera_y,
                obj.width * self.SCALE,
                obj.height * self.SCALE
            )
            thing_collision.append(thing_rect)
        return thing_collision

    def blit_object_collision(self, screen):
        layer = self.TILEMAP.get_layer_by_name("bottle_collision")
        for obj in layer:
            r = pygame.Rect(
                obj.x * self.SCALE + self.camera_x - self.MOVE_MAP,
                obj.y * self.SCALE + self.camera_y,
                obj.width * self.SCALE,
                obj.height * self.SCALE
            )
            pygame.draw.rect(screen, (230, 150, 240), r, 4)

    def delete_tile(self, screen_rect: pygame.Rect):
        layer = self.TILEMAP.get_layer_by_name("bottle")
        bottle_layer = self.TILEMAP.get_layer_by_name("bottle_collision")

        # Удаляем тайл по центру rect (как и раньше)
        world_x = screen_rect.centerx - self.camera_x + self.MOVE_MAP
        world_y = screen_rect.centery - self.camera_y

        column = int(world_x // self.WIDTH)
        row = int(world_y // self.HEIGHT)
        if 0 <= row < len(layer.data) and 0 <= column < len(layer.data[row]):
            layer.data[row][column] = 0

        # Переводим screen_rect -> TMX rect
        tmx_rect = pygame.Rect(
            (screen_rect.x - self.camera_x + self.MOVE_MAP) / self.SCALE,
            (screen_rect.y - self.camera_y) / self.SCALE,
            screen_rect.width / self.SCALE,
            screen_rect.height / self.SCALE
        )

        for obj in list(bottle_layer):
            obj_rect = pygame.Rect(obj.x, obj.y, obj.width, obj.height)
            if obj_rect.colliderect(tmx_rect):
                bottle_layer.remove(obj)
                break
            


level = Map(file_name="level.tmx", pixel_size=50)
