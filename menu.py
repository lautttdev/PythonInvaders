import pygame
from pathlib import Path
from config import SIZE

FONT_PATH = Path("Resources") / "ARCADE_R.TTF"

class Menu:
    def __init__(self, GAME, screen):
        self.GAME = GAME
        self.screen = screen
        self.delta = 0

        self.showing = False
        self.state = "SCREEN_1"
        self.font = pygame.font.Font(FONT_PATH, 32)

        self.screen_1_timer = 0
        self.sreen_1_timer_max = 3
        self.screen_1_text = self.font.render("PLAYER 1", False, (255, 255, 255))
        self.screen_1_text_2 = self.font.render("START", False, (255, 255, 255))

        self.screen_2_timer = 0
        self.screen_2_timer_max = 1.5

        self.screen_3_timer = 0
        self.screen_3_timer_max = 2.5
        self.screen_3_text = self.font.render("GG!", False, ((83, 252, 83)))
    

    def show(self, *args):
        if args:
            self.state = args[0]

        self.showing = True
        return self.showing
    

    def hide(self):
        self.showing = False
        return self.showing
    

    def change_screen(self, screen):
        self.state = screen
    

    def _show_screen_1(self):
        self.screen_1_timer += self.delta

        if self.screen_1_timer >= self.sreen_1_timer_max:
            self.screen_1_timer = 0
            self.GAME.set_gamestate("GENERATING_GAME")
            return self.hide()

        self.screen.fill("black")
        self.screen.blit(self.screen_1_text, (SIZE[0] / 2, (SIZE[1] / 2) - 30))
        self.screen.blit(self.screen_1_text_2, (SIZE[0] / 2, (SIZE[1] / 2) + 30))
    

    def _show_screen_2(self):
        self.screen_2_timer += self.delta

        if self.screen_2_timer >= self.screen_2_timer_max:
            self.screen_2_timer = 0
            self.GAME.set_gamestate("GENERATING_GAME")
            return self.hide()

        self.screen.fill("black")
        self.screen_2_text = self.font.render(str(self.GAME.PLAYER.lives), False, (255, 255, 255))
        self.screen.blit(self.screen_1_text, (SIZE[0] / 2, SIZE[1] / 2))
    

    def _show_screen_3(self):
        self.screen_3_timer += self.delta

        if self.screen_3_timer >= self.screen_3_timer_max:
            self.screen_3_timer = 0
            self.GAME.set_gamestate("MENU")
            return self.hide()

        self.screen.fill("black")
        self.screen.blit(self.screen_3_text, (SIZE[0] / 2, SIZE[1] / 2))


    def process(self, **kwargs):
        self.delta = kwargs["delta"]

        if self.showing:
            match self.state:
                case "SCREEN_1": self._show_screen_1()
                case "SCREEN_2": self._show_screen_2()
                case "SCREEN_3": self._show_screen_3()