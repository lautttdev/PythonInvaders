import pygame
from spritesheet import SPRITESHEET
from bullet import Bullet
from matrix import *
from animator import Animation
from config import SIZE
from random import choice, randrange
from marker import Marker

class Alien(pygame.sprite.Sprite):
    ALIEN_1_POSITIONS = [
        (x, y)
        for y, row in enumerate(MAP)
        for x, col in enumerate(row)
        if col == 1
    ]

    ALIEN_2_POSITIONS = [
        (x, y)
        for y, row in enumerate(MAP)
        for x, col in enumerate(row)
        if col == 2
    ]

    ALIEN_3_POSITIONS = [
        (x, y)
        for y, row in enumerate(MAP)
        for x, col in enumerate(row)
        if col == 3
    ]

    TOTAL_ALIENS = 0

    direction = "right"
    speed_x = 15
    speed_y = 6.7

    shoot_cooldown = 1.3
    shoot_timer = 0


    def __init__(self, GAME, SCREEN, alien_type, aliens_group, bullet_group, shield_group, player_group, ovni_group):
        super().__init__()
        self.GAME = GAME
        self.SCREEN = SCREEN
        self.points = 0

        self.alien_type = alien_type
        self.aliens_group = aliens_group
        self.bullet_group = bullet_group
        self.shield_group = shield_group
        self.player_group = player_group
        self.ovni_group = ovni_group

        match self.alien_type:
            case 1: self.points = 500
            case 2: self.points = 300
            case 3: self.points = 100
            case "red_ovni": self.points = 999

        self.current_state = "idle"
        self.delta = 0

        self.pos_x = 0.0

        self.animations = {
            "idle": Animation(
                [
                    SPRITESHEET.aliens[f"alien_{alien_type}"]["anim_1"],
                    SPRITESHEET.aliens[f"alien_{alien_type}"]["anim_2"]
                ],
                0.3
            )
        }

        self.image = self.animations[self.current_state].get_frame()
        self.rect = self.image.get_rect()

    
    def move(self):
        self.pos_x += (Alien.speed_x if self.direction == "right" else -Alien.speed_x) * self.delta
        self.rect.x = round(self.pos_x)


    def move_down(self):
        for alien in self.aliens_group.sprites():
            alien.rect.y += Alien.speed_y


    def harder(self):
        Alien.speed_x = min(Alien.speed_x * 1.2, 100)
        Alien.speed_y = min(Alien.speed_y * 1.1, 20)
        Alien.shoot_cooldown = max(Alien.shoot_cooldown - 0.1, 0.1)


    def check_collisions(self):
        rightmost_alien = max(self.aliens_group, key=lambda a: a.rect.right)
        leftmost_alien = min(self.aliens_group, key=lambda a: a.rect.left)

        if rightmost_alien.rect.right >= SIZE[0]:
            Alien.direction = "left"
            self.move_down()
            self.harder()
        elif leftmost_alien.rect.left <= 0:
            Alien.direction = "right"
            self.move_down()
            self.harder()
    

    def kill(self):
        if not self.alive():
            return

        Alien.TOTAL_ALIENS -= 1
        self.GAME.POINTS += self.points

        marker = Marker(self.GAME, self.SCREEN)
        marker.play(self.points, self.rect.center)
        return super().kill()
    
    
    def spawn(self, spawn_pos):
        Alien.TOTAL_ALIENS += 1

        spawn_pos_x, spawn_pos_y = spawn_pos[0] * TILE_SIZE[0], spawn_pos[1] * TILE_SIZE[1]
        self.pos_x = spawn_pos_x
        self.rect.x = round(self.pos_x)
        self.rect.top = spawn_pos_y
        self.aliens_group.add(self)
            

    def anim(self):
        animation = self.animations[self.current_state]
        animation.update(self.delta)

        self.image = animation.get_frame()


    def shoot(self, alien_pos):
        bullet = Bullet(self.bullet_group, self.aliens_group, self.shield_group, self.player_group, "enemy", self.ovni_group)
        bullet.spawn(alien_pos)


    @classmethod
    def pick_shoot(cls, self, delta):
        cls.shoot_timer += delta
        if cls.shoot_timer >= cls.shoot_cooldown:
            cls.shoot_timer = 0

            alien = choice(self.aliens_group.sprites())

            if choice([True, False]):
                alien.shoot((alien.rect.centerx, alien.rect.bottom))
    

    @classmethod
    def despawn_aliens(cls, self):
        for alien in self.aliens_group:
            pass


    def update(self, *args, **kwargs):
        self.delta = kwargs["delta"]

        self.anim()

        self.move()

        if self == self.aliens_group.sprites()[0]:
            self.check_collisions()
            Alien.pick_shoot(self, self.delta)

        return super().update(*args, **kwargs)


class Ovni(Alien):
    SPAWN_COOLDOWN = randrange(20, 50)
    SPAWN_TIME = 0


    def __init__(self, GAME, SCREEN, alien_type, aliens_group, bullet_group, shield_group, player_group, ovni_group):
        super().__init__(GAME, SCREEN, alien_type, aliens_group, bullet_group, shield_group, player_group, ovni_group)
        self.ovni_group = ovni_group

        self.image = SPRITESHEET.aliens["alien_red_ovni"]["anim_1"]
        self.rect = self.image.get_rect()

        self.last_direction = None
        self.speed_x = 100

        self.active = False


    def spawn(self):
        Alien.TOTAL_ALIENS += 1
        self.last_direction = None
        self.active = True
        
        spawn_pos_x = (0 if self.direction == "right" else SIZE[0])
        spawn_pos_y = 1 * TILE_SIZE[1]

        self.pos_x = spawn_pos_x
        self.rect.x = round(self.pos_x)

        self.rect.top = spawn_pos_y
        self.ovni_group.add(self)


    def check_collisions(self):
        if not self.alive():
            return
        
        if self.rect.x > SIZE[0] or self.rect.x < 0:
            self.kill()


    def anim(self):
        pass


    def move(self):
        if self.last_direction == None:
            self.last_direction = self.direction
            return

        self.pos_x += (
            self.speed_x
            if self.last_direction == "right"
            else -self.speed_x
        ) * self.delta

        self.rect.x = round(self.pos_x)


    @classmethod
    def ovni_spawn(cls, self, delta):
        cls.SPAWN_TIME += delta

        if cls.SPAWN_TIME >= cls.SPAWN_COOLDOWN:
            self.spawn()

            cls.SPAWN_COOLDOWN = randrange(10, 19)
            cls.SPAWN_TIME = 0

    
    def kill(self):
        self.active = False
        return super().kill()
    

    def update(self, *args, **kwargs):
        self.delta = kwargs["delta"]

        if not self.active:
            self.ovni_spawn(self, kwargs["delta"])
            return

        self.delta = kwargs["delta"]

        self.move()
        self.check_collisions()