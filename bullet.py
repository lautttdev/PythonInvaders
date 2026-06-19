import pygame
from spritesheet import SPRITESHEET


def is_alive(func):
    def wrapper(self, *args, **kwargs):
        if self.current_state != "exploding" and self.current_state != "dead":
            return func(self, *args, **kwargs)
    
    return wrapper


class Bullet(pygame.sprite.Sprite):
    def __init__(self, bullet_group, enemy_group, shield_group, player_group, bullet_parent, ovni_group):
        super().__init__()
        self.bullet_group = bullet_group
        self.enemy_group = enemy_group
        self.shield_group = shield_group
        self.player_group = player_group
        self.bullet_parent = bullet_parent
        self.ovni_group = ovni_group

        self.image = SPRITESHEET.shoot["bullet"].copy()
        self.rect = self.image.get_rect()
        self.image = pygame.transform.flip(self.image, False, True if self.bullet_parent == "enemy" else False)

        self.speed = (-400 if bullet_parent == "player" else 400)
        self.velocity_y = 0
        self.delta = 0

        self.damage = 1

        self.explosion_duration = 0.2
        self.explotion_time = 0

        self.current_state = "init"
        self.collision_point = None
        self.collided = False
    

    def state_machine(self):
        match self.current_state:
            case "init":
                self.current_state = "idle"
            case "idle":
                self.check_collisions()
                self.move()
            case "exploding":
                self.explode()
            case "dead":
                self.kill()


    def spawn(self, spawn_pos):
        self.rect.center = spawn_pos
        self.bullet_group.add(self)
    

    @is_alive
    def move(self):
        self.rect.y += self.speed * self.delta
    

    def explode(self):
        if not self.collided:
            self.collided = True

            if self.collision_point is not None:
                self.rect.center = self.collision_point

        self.image = SPRITESHEET.shoot["impact"].copy()
        self.explotion_time += self.delta

        if self.explotion_time >= self.explosion_duration:
            self.current_state = "dead"

    @is_alive
    def check_collisions(self):
        if self.rect.y < 0:
            self.current_state = "dead"
            return

        for enemy in self.enemy_group:
            if self.rect.colliderect(enemy.rect) and self.bullet_parent == "player":
                enemy.kill()
                self.current_state = "exploding"
                return
        
        for ovni in self.ovni_group:
            if self.rect.colliderect(ovni.rect) and self.bullet_parent == "player":
                ovni.kill()
                self.current_state = "exploding"
                return
        
        if self.rect.colliderect(self.player_group.sprites()[0].rect) and self.bullet_parent == "enemy":
            self.player_group.sprites()[0].get_hit(self.damage)
            self.current_state = "exploding"
            return
        
        for shield in self.shield_group:
            if shield.check_collisions(self):
                self.current_state = "exploding"
                return  


    def update(self, *args, **kwargs):
        self.delta = kwargs["delta"]
        self.state_machine()

        return super().update(*args, **kwargs)
