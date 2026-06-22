import pygame
import math
from settings import *


class Bullet(pygame.sprite.Sprite):
    def __init__(self, x, y, dx, dy):
        super().__init__()

        self.image = pygame.Surface((12, 12), pygame.SRCALPHA)
        pygame.draw.circle(self.image, WHITE, (6, 6), 6)

        self.rect = self.image.get_rect()
        self.rect.center = (x, y)

        # normalize direction so speed is constant regardless of diagonal
        dist = math.hypot(dx, dy)
        if dist == 0:
            dist = 1
        self.vel_x = (dx / dist) * BULLET_SPEED
        self.vel_y = (dy / dist) * BULLET_SPEED

        # use floats so diagonal movement is smooth
        self.float_x = float(self.rect.x)
        self.float_y = float(self.rect.y)

    def update(self):
        self.float_x += self.vel_x
        self.float_y += self.vel_y
        self.rect.x = int(self.float_x)
        self.rect.y = int(self.float_y)

        # remove once off screen
        if (self.rect.right < 0 or self.rect.left > SCREEN_WIDTH
                or self.rect.bottom < 0 or self.rect.top > SCREEN_HEIGHT):
            self.kill()
