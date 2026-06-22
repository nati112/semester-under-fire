import pygame
from settings import *


class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()

        self.size = PLAYER_SIZE

        # build base image once; scaling always uses this original
        self.original_image = pygame.Surface((PLAYER_SIZE, PLAYER_SIZE), pygame.SRCALPHA)
        pygame.draw.polygon(self.original_image, BLUE, [
            (PLAYER_SIZE // 2, 0),
            (PLAYER_SIZE, PLAYER_SIZE),
            (0, PLAYER_SIZE),
        ])
        self.image = self.original_image.copy()
        self.rect = self.image.get_rect()
        self.rect.center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)

        self.speed = PLAYER_SPEED
        self.lives = PLAYER_LIVES
        self.score = 0

        # invincibility / flicker state
        self.invincible = False
        self.invincible_timer = 0
        self.visible = True
        self.flicker_counter = 0

        # shooting
        self.shoot_cooldown = 0

        # last movement direction for aiming (default: shoot up)
        self.aim_dx = 0
        self.aim_dy = -1

    def update(self):
        self._handle_movement()
        self._update_invincibility()
        if self.shoot_cooldown > 0:
            self.shoot_cooldown -= 1

    def _handle_movement(self):
        keys = pygame.key.get_pressed()
        dx = 0
        dy = 0

        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            dx -= self.speed
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            dx += self.speed
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            dy -= self.speed
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            dy += self.speed

        self.rect.x += dx
        self.rect.y += dy

        # remember last direction so bullets fire that way
        if dx != 0 or dy != 0:
            self.aim_dx = dx
            self.aim_dy = dy

        # keep inside screen bounds
        self.rect.clamp_ip(pygame.Rect(0, 0, SCREEN_WIDTH, SCREEN_HEIGHT))

    def _update_invincibility(self):
        if not self.invincible:
            return
        self.invincible_timer -= 1
        self.flicker_counter += 1
        # toggle visibility every 5 frames → flicker effect
        self.visible = (self.flicker_counter % 10) < 5
        if self.invincible_timer <= 0:
            self.invincible = False
            self.visible = True

    def take_hit(self):
        """Called when player touches an enemy. Returns True if damage was dealt."""
        if self.invincible:
            return False
        self.lives -= 1
        self.invincible = True
        self.invincible_timer = INVINCIBLE_DURATION
        self.flicker_counter = 0
        return True

    def collect(self, collectible_type):
        """Add score and grow the player slightly."""
        self.score += SCORE_PER_COLLECTIBLE.get(collectible_type, 10)
        new_size = min(self.size + 3, MAX_PLAYER_SIZE)
        if new_size != self.size:
            self.size = new_size
            center = self.rect.center
            self.image = pygame.transform.scale(self.original_image, (new_size, new_size))
            self.rect = self.image.get_rect(center=center)

    def can_shoot(self):
        return self.shoot_cooldown <= 0

    def fire(self):
        """Mark the player as having just shot. Returns aim direction."""
        self.shoot_cooldown = BULLET_COOLDOWN
        return self.aim_dx, self.aim_dy

    def is_dead(self):
        return self.lives <= 0

    def draw(self, surface):
        """Draw player — skip every other 5 frames while invincible (flicker)."""
        if self.visible:
            surface.blit(self.image, self.rect)
