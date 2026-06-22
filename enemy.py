import pygame
import random
import math
from settings import *


def random_edge_position(size=35):
    """Return (x, y) just outside one of the four screen edges."""
    side = random.choice(["top", "bottom", "left", "right"])
    if side == "top":
        return random.randint(0, SCREEN_WIDTH), -size
    elif side == "bottom":
        return random.randint(0, SCREEN_WIDTH), SCREEN_HEIGHT + size
    elif side == "left":
        return -size, random.randint(0, SCREEN_HEIGHT)
    else:
        return SCREEN_WIDTH + size, random.randint(0, SCREEN_HEIGHT)


class Enemy(pygame.sprite.Sprite):
    """Base class — all enemies share this structure."""

    def __init__(self, x, y, speed, color, size=35):
        super().__init__()
        self.speed = speed

        self.image = pygame.Surface((size, size), pygame.SRCALPHA)
        self._draw_shape(size, color)

        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

    def _draw_shape(self, size, color):
        """Subclasses override this to look different."""
        pygame.draw.rect(self.image, color, (0, 0, size, size), border_radius=6)

    def update(self, player_rect=None):
        """Subclasses override to define movement."""
        pass


class Professor(Enemy):
    """Angry professor — always chases the player."""

    def __init__(self):
        x, y = random_edge_position()
        super().__init__(x, y, PROFESSOR_SPEED, (200, 50, 50))
        # draw glasses to look like a professor
        pygame.draw.circle(self.image, WHITE, (10, 14), 7, 2)
        pygame.draw.circle(self.image, WHITE, (25, 14), 7, 2)
        pygame.draw.line(self.image, WHITE, (17, 14), (18, 14), 2)

    def update(self, player_rect=None):
        if player_rect is None:
            return
        dx = player_rect.centerx - self.rect.centerx
        dy = player_rect.centery - self.rect.centery
        dist = math.hypot(dx, dy)
        if dist != 0:
            self.rect.x += int(dx / dist * self.speed)
            self.rect.y += int(dy / dist * self.speed)


class Missile(Enemy):
    """Falls straight down from the top of the screen."""

    def __init__(self):
        x = random.randint(20, SCREEN_WIDTH - 20)
        super().__init__(x, -50, MISSILE_SPEED, (220, 120, 30), size=20)

    def _draw_shape(self, size, color):
        pygame.draw.polygon(self.image, color, [
            (size // 2, 0),
            (size, size),
            (0, size),
        ])

    def update(self, player_rect=None):
        self.rect.y += self.speed
        if self.rect.top > SCREEN_HEIGHT:
            self.kill()


class Deadline(Enemy):
    """A looming deadline — slower than the professor but relentless."""

    def __init__(self):
        x, y = random_edge_position(40)
        super().__init__(x, y, DEADLINE_SPEED, (130, 50, 200), size=40)

    def _draw_shape(self, size, color):
        pygame.draw.rect(self.image, color, (0, 0, size, size), border_radius=3)
        font = pygame.font.SysFont("Arial", 10, bold=True)
        label = font.render("DL", True, WHITE)
        self.image.blit(label, label.get_rect(center=(size // 2, size // 2)))

    def update(self, player_rect=None):
        if player_rect is None:
            return
        dx = player_rect.centerx - self.rect.centerx
        dy = player_rect.centery - self.rect.centery
        dist = math.hypot(dx, dy)
        if dist != 0:
            self.rect.x += int(dx / dist * self.speed)
            self.rect.y += int(dy / dist * self.speed)


class Officer(Enemy):
    """Rare military officer — bounces around randomly.
    If the player touches him they lose a life and see a 'DRAFTED!' effect."""

    def __init__(self):
        x, y = random_edge_position(45)
        super().__init__(x, y, OFFICER_SPEED, (50, 80, 180), size=45)
        # random starting direction
        self.dx = random.choice([-1, 1]) * self.speed
        self.dy = random.choice([-1, 1]) * self.speed

    def _draw_shape(self, size, color):
        pygame.draw.rect(self.image, color, (0, 0, size, size), border_radius=4)
        font = pygame.font.SysFont("Arial", 11, bold=True)
        label = font.render("IDF", True, WHITE)
        self.image.blit(label, label.get_rect(center=(size // 2, size // 2)))

    def update(self, player_rect=None):
        self.rect.x += self.dx
        self.rect.y += self.dy
        # bounce off walls
        if self.rect.left < 0 or self.rect.right > SCREEN_WIDTH:
            self.dx *= -1
        if self.rect.top < 0 or self.rect.bottom > SCREEN_HEIGHT:
            self.dy *= -1


# ---------- factory ----------

def spawn_enemy_for_level(level):
    """Create a random enemy. Higher levels unlock tougher types and faster speeds."""
    choices = [Professor, Missile, Deadline]
    if level >= 3:
        # Officer appears only from level 3 onward
        choices.append(Officer)

    EnemyClass = random.choice(choices)
    enemy = EnemyClass()
    enemy.speed += (level - 1) * SPEED_INCREASE_PER_LEVEL
    return enemy
