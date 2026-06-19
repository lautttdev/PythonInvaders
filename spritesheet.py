import pygame
from pathlib import Path
from config import SCALED_SPRITE_SIZE, SCALE_SPRITE_SIZE

SPRITESHEET_PATH = Path("Resources") / "sheet.png"

class Spritesheet:
    def __init__(self):
        self.spritesheet = pygame.image.load(SPRITESHEET_PATH).convert_alpha()

        self.player = {
            "player": self.get_sprite(280, 38, 26, 16),
            "player_explosion": self.get_sprite(372, 93, 20, 8),
            "player_destroyed": self.get_sprite(483, 75, 44, 32)}

        self.shoot = {
            "bullet": self.get_sprite(416, 87, 6, 12),
            "impact": self.get_sprite(438, 84, 22, 16)
        }

        self.aliens = {
            "alien_1": {
                "anim_1": self.get_sprite(10, 35, 16, 12),
                "anim_2": self.get_sprite(43, 35, 16, 12)
            },
            "alien_2": {
                "anim_1": self.get_sprite(77, 37, 22, 12),
                "anim_2": self.get_sprite(110, 37, 22, 12)
            },
            "alien_3": {
                "anim_1": self.get_sprite(150, 36, 24, 16),
                "anim_2": self.get_sprite(182, 36, 24, 16)
            },
            "alien_red_ovni": {
                "anim_1": self.get_sprite(218, 34, 48, 21),
                "anim_2": self.get_sprite(218, 34, 48, 21)
            }
        }

        self.shield = {
            "100": self.get_sprite(319, 23, 44, 32),
            "75": self.get_sprite(376, 29, 16, 24),
            "50": self.get_sprite(404, 21, 16, 32),
            "25": self.get_sprite(431, 20, 26, 32),
            "0": self.get_sprite(483, 20, 44, 32),
        }

        self.text = {
            "hi-score": self.get_sprite(10, 73, 64, 14),
            "credit": self.get_sprite(25, 107, 54, 14),
            "0": self.get_sprite(161, 73, 10, 14),
            "1": self.get_sprite(177, 73, 10, 14),
            "2": self.get_sprite(193, 73, 10, 14),
            "3": self.get_sprite(209, 73, 10, 14),
            "4": self.get_sprite(225, 73, 10, 14),
            "5": self.get_sprite(241, 73, 10, 14),
            "7": self.get_sprite(257, 73, 10, 14),
        }


    def get_sprite(self, x, y, width, heigth):
        sprite = pygame.Surface((width, heigth), pygame.SRCALPHA)
        sprite.blit(self.spritesheet, (0, 0), (x, y, width, heigth))
        sprite.set_colorkey("black")
        #sprite = pygame.transform.scale(sprite, SCALED_SPRITE_SIZE)
        sprite = pygame.transform.scale_by(sprite, SCALE_SPRITE_SIZE)

        return sprite

SPRITESHEET = Spritesheet()