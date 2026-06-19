import pygame
from spritesheet import SPRITESHEET
from config import SIZE
from bullet import Bullet

def is_alive(func):
    def wrapper(self, *args, **kwargs):
        if self.current_state != "dead":
            return func(self, *args, **kwargs)
    
    return wrapper


class Player(pygame.sprite.Sprite):
    spawn_pos = (SIZE[0] / 2, SIZE[1] - 67)

    def __init__(self, player_group, bullet_group, enemy_group, shield_group, ovni_group):
        super().__init__()
        self.player_group = player_group
        self.player_group.add(self)

        self.bullet_group = bullet_group
        self.enemy_group = enemy_group
        self.shield_group = shield_group
        self.ovni_group = ovni_group

        self.image = SPRITESHEET.player["player"].copy()
        self.rect = self.image.get_rect()

        self.hit_timer = 0
        self.hit_timer_max = 0.3
        self.original_sprite = SPRITESHEET.player["player"].copy()
        self.red_sprite = self.make_red_sprite()

        self.speed = 100
        self.velocity_x = 0
        self.delta = 0

        self.current_state = None

        self.max_health = 5
        self.health = self.max_health

        self.max_lives = 3
        self.lives = self.max_lives

        self.keys = None
        self.space_pressed = False

        self.shoot_cooldown = 300
        self.last_shot = 0

    
    def spawn(self):
        self.current_state = "init"
        self.player_group.add(self)
    

    def state_machine(self):
        match self.current_state:
            case "init":
                self.image = SPRITESHEET.player["player"].copy()
                self.rect.center = self.spawn_pos
                self.current_state = "idle"
                self.player_group.add(self)
            
            case "idle":
                self.move()
                self.shoot()
            
            case "dead":
                self.image = SPRITESHEET.player["player_explosion"].copy()
                self.health = self.max_health
    

    @is_alive
    def move(self):
        self.rect.clamp_ip((0, 0, SIZE[0], SIZE[1]))

        self.keys = pygame.key.get_pressed()
        self.velocity_x = 0

        if self.keys[pygame.K_a] or self.keys[pygame.K_LEFT]: self.velocity_x = -self.speed
        elif self.keys[pygame.K_d] or self.keys[pygame.K_RIGHT]: self.velocity_x = self.speed

        self.rect.x += self.velocity_x * self.delta
    

    @is_alive
    def get_hit(self, enemy_damage):
        self.health -= enemy_damage

        if self.health < 1:
            self.current_state = "dead"
            self.lives -= 1
            return
        
        self.image = self.red_sprite
        self.hit_timer = self.hit_timer_max
    

    def check_hit_timer(self):
        if self.hit_timer > 0:
            self.hit_timer -= self.delta

            if self.hit_timer <= 0:
                self.image = self.original_sprite.copy()


    @is_alive
    def shoot(self):
        current_time = pygame.time.get_ticks()

        if self.space_pressed and current_time - self.last_shot > self.shoot_cooldown:
            bullet = Bullet(self.bullet_group, self.enemy_group, self.shield_group, self.player_group, "player", self.ovni_group)
            bullet.spawn((self.rect.centerx, self.rect.top))

            self.space_pressed = False
            self.last_shot = current_time


    def update(self, *args, **kwargs):
        self.delta = kwargs["delta"]
        self.state_machine()

        self.check_hit_timer()

        return super().update(*args, **kwargs)
    

    def make_red_sprite(self):
        red_sprite = self.original_sprite.copy()

        pixels = pygame.PixelArray(red_sprite)
        pixels.replace(((83, 252, 83, 171)), (237, 28, 36))
        pixels.replace(((0, 252, 0, 255)), (237, 28, 36))
        del pixels

        return red_sprite