import pygame
from spritesheet import SPRITESHEET
from pathlib import Path
from config import *
from matrix import TILE_SIZE

FONT_PATH = Path("Resources") / "ARCADE_R.TTF"

class UI:
    def __init__(self, screen, game, player):
        self.player_sprite = pygame.transform.scale_by(SPRITESHEET.player["player"], (0.5, 0.5))
        self.screen = screen
        self.player = player
        self.game = game

        self.font = pygame.font.Font(FONT_PATH, 12)
    
    
    def _draw_bottom_right(self):
        text = self.font.render(f"{str(self.game.POINTS)}", False, (255, 255, 255, 255))
        self.screen.blit(text, (SIZE[0] / 4 * 3, 550))


    def _draw_bottom_left(self):
        text = self.font.render(str(self.player.lives), False, (255, 255, 255))
        self.screen.blit(text, (60, 550))

        icon_pos_x = 76

        for i in range(self.player.lives):
            player_icon = self.player_sprite.copy()
            self.screen.blit(player_icon, (icon_pos_x, 546))
            
            icon_pos_x += TILE_SIZE[0]

    
    def draw_ui(self):
        self._draw_bottom_left()
        self._draw_bottom_right()
    
