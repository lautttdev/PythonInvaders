import pygame
from spritesheet import SPRITESHEET
from matrix import *

SPAWNEABLE_TILES = [
    (x, y)
    for y, row in enumerate(MAP)
    for x, col in enumerate(row)
    if col == 4
]


class Shield(pygame.sprite.Sprite):
    SHIELDS_SPAWNED = 0

    def __init__(self, shield_group, enemy_group, player_group):
        super().__init__()
        self.shield_group = shield_group
        self.enemy_group = enemy_group
        self.player_group = player_group

        self.player_bullet_group = player_group.sprites()[0].bullet_group

        self.hp = 100

        self.image = SPRITESHEET.shield[str(self.hp)].copy()
        self.rect = self.image.get_rect()
        self.mask = pygame.mask.from_surface(self.image)
    

    def spawn(self):
        spawn_pos_x, spawn_pos_y = SPAWNEABLE_TILES.copy()[Shield.SHIELDS_SPAWNED][0] * TILE_SIZE[0], SPAWNEABLE_TILES.copy()[Shield.SHIELDS_SPAWNED][1] * TILE_SIZE[1]

        self.rect.topleft = (spawn_pos_x, spawn_pos_y)
        self.shield_group.add(self)
        Shield.SHIELDS_SPAWNED += 1
    

    def check_collisions(self, bullet):
        if not self.rect.colliderect(bullet.rect):
            return False

        collision_point = bullet.rect.centerx - self.rect.left, bullet.rect.centery - self.rect.top

        if not self.get_rect_in_mask(collision_point):
            return False
            

        bullet.collision_point = (bullet.rect.centerx, bullet.rect.centery)
        self.edit_pixels(collision_point)
        self.edit_mask()

        return True
        

    def get_rect_in_mask(self, point):
        try:
            point = (int(point[0]), int(point[1]))
            return self.mask.get_at(point) == 1
            
        except IndexError:
            return False


    def kill(self):
        return super().kill()


    def edit_pixels(self, collision_point):
        pygame.draw.circle(self.image, (255, 0, 0, 0), collision_point, radius=8, width=0)

    def edit_mask(self):
        self.mask = pygame.mask.from_surface(self.image)