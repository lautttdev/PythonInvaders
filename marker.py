import pygame
from pathlib import Path
from matrix import TILE_SIZE

FONT_PATH = Path("Resources") / "ARCADE_R.TTF"

class Marker:
    def __init__(self, game, screen):
        self.screen = screen
        self.game = game

        self.markers_group = self.game.MARKERS_GROUP

        self.font = pygame.font.Font(FONT_PATH, 12)

        self.pos = None
        self.points = None

        self.max_anim_time = 0.6
        self.anim_time = 0
    

    def play(self, points, pos):
        self.points = points
        self.pos = pos
        self.markers_group.append(self)

    
    def show(self):
        self.anim_time += self.game.DT

        if self.anim_time >= self.max_anim_time:
            return False

        text = self.font.render(str(self.points), False, (255, 255, 255))
        self.screen.blit(text, self.pos)

        if self.anim_time <= 0.3:
            self.pos = (self.pos[0], self.pos[1] - 1)

        return True