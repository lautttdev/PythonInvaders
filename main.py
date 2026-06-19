import pygame
pygame.init()

from config import * 
SCREEN = pygame.display.set_mode(SIZE)

from ui import UI
from menu import Menu

from player import Player
from shield import Shield
from enemy import Alien, Ovni
from spritesheet import SPRITESHEET as icon

FAVICON = icon.player["player"]


class Game:
    CLOCK = pygame.time.Clock()
    DT = 0
    POINTS = 0

    MARKERS_GROUP = [] 

    def __init__(self):
        self.PLAYER_GROUP = pygame.sprite.Group()
        self.BULLET_GROUP = pygame.sprite.Group()
        self.ENEMY_GROUP = pygame.sprite.Group()
        self.SHIELD_GROUP = pygame.sprite.Group()
        self.OVNI_GROUP = pygame.sprite.Group()

        self.PLAYER = Player(self.PLAYER_GROUP, self.BULLET_GROUP, self.ENEMY_GROUP, self.SHIELD_GROUP, self.OVNI_GROUP)
        self.OVNI = Ovni(self, SCREEN, "red_ovni", self.ENEMY_GROUP, self.BULLET_GROUP, self.SHIELD_GROUP, self.PLAYER_GROUP, self.OVNI_GROUP)

        self.MENU = Menu(self, SCREEN)
        self.UI = UI(SCREEN, Game, self.PLAYER)
        
        self.GAME_STATE = "MENU"

        pygame.display.set_caption("Python Invaders!")
        pygame.display.set_icon(FAVICON)

    
    def gamestate(self):
        match self.GAME_STATE:
            case "MENU":
                self.MENU.show("SCREEN_1")
            
            case "GENERATING_GAME":
                self.on_ready()
                self.set_gamestate("GAME_SCREEN")

            case "GAME_SCREEN":
                GAME.draw_all()
                GAME.update()
            
            case "DEATH_MENU":
                self.MENU.show("SCREEN_2")
            
            case "WIN_MENU":
                self.MENU.show("SCREEN_3")
    

    def set_gamestate(self, state):
        self.GAME_STATE = state


    def get_gamestate(self, *args):
        if args:
            return GAME.GAME_STATE == args[0]
        return GAME.GAME_STATE


    def check_win_loss(self):
        if GAME.get_gamestate("GAME_SCREEN"):
            if self.PLAYER.lives > 0:
                if len(self.ENEMY_GROUP) == 0 and self.PLAYER.current_state != "dead":
                    self.RESET(True)
                    self.set_gamestate("WIN_MENU")
                    return

                if self.PLAYER.current_state == "dead":
                    self.RESET()
                    self.set_gamestate("DEATH_MENU")
                    return
            
            else:
                self.RESET(True)
                self.set_gamestate("MENU")


    def spawn_shields(self):
        for i in range(4):
            shield = Shield(self.SHIELD_GROUP, self.ENEMY_GROUP, self.PLAYER_GROUP)
            shield.spawn()


    def spawn_aliens(self):
        for alien_1_pos in Alien.ALIEN_1_POSITIONS.copy():
            alien = Alien(Game, SCREEN, 1, self.ENEMY_GROUP, self.BULLET_GROUP, self.SHIELD_GROUP, self.PLAYER_GROUP, self.OVNI_GROUP)
            alien.spawn(alien_1_pos)
        for alien_2_pos in Alien.ALIEN_2_POSITIONS.copy():
            alien = Alien(Game, SCREEN, 2, self.ENEMY_GROUP, self.BULLET_GROUP, self.SHIELD_GROUP, self.PLAYER_GROUP, self.OVNI_GROUP)
            alien.spawn(alien_2_pos)
        for alien_3_pos in Alien.ALIEN_3_POSITIONS.copy():
            alien = Alien(Game, SCREEN, 3, self.ENEMY_GROUP, self.BULLET_GROUP, self.SHIELD_GROUP, self.PLAYER_GROUP, self.OVNI_GROUP)
            alien.spawn(alien_3_pos)


    def RESET(self, all=False):
        if all: 
            self.PLAYER_GROUP.empty()
            self.PLAYER.lives = self.PLAYER.max_lives
            self.PLAYER.health = self.PLAYER.max_health

        self.PLAYER.current_state = "init"
        self.OVNI_GROUP.empty()
        self.ENEMY_GROUP.empty(); Alien.TOTAL_ALIENS = 0
        self.BULLET_GROUP.empty()
        self.SHIELD_GROUP.empty(); Shield.SHIELDS_SPAWNED = 0
        self.MARKERS_GROUP.clear()


    def generate_game(self):
        self.PLAYER.spawn()
        self.spawn_shields()
        self.spawn_aliens()


    def draw_all(self):
        SCREEN.fill("black")
        self.PLAYER_GROUP.draw(SCREEN)
        self.SHIELD_GROUP.draw(SCREEN)
        self.ENEMY_GROUP.draw(SCREEN)   
        self.BULLET_GROUP.draw(SCREEN)
        self.OVNI_GROUP.draw(SCREEN)

        Game.MARKERS_GROUP[:] = [
            marker
            for marker in Game.MARKERS_GROUP
            if marker.show()
]

        self.UI.draw_ui()
        

    def update(self):
        self.PLAYER_GROUP.update(delta=Game.DT)
        self.BULLET_GROUP.update(delta=Game.DT) 
        self.ENEMY_GROUP.update(delta=Game.DT)
        self.OVNI.update(ovni=self.OVNI, delta=Game.DT)


    def on_ready(self):
        self.generate_game()


GAME = Game()

in_process = True

while in_process:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            in_process = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_j:
                GAME.PLAYER.get_hit(1)
            if event.key == pygame.K_k:
                GAME.ENEMY_GROUP.empty()
        if event.type == pygame.KEYDOWN and GAME.get_gamestate("GAME_SCREEN"):
            if event.key == pygame.K_SPACE:
                GAME.PLAYER.space_pressed = True

    GAME.gamestate()
    GAME.MENU.process(delta=GAME.DT)
    GAME.check_win_loss()

    Game.DT = Game.CLOCK.tick(60) / 1000
    pygame.display.flip()

pygame.quit()