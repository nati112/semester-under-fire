import pygame
import random
from settings import *


# Visual color for each resource type
COLLECTIBLE_COLORS = {
    "coffee":       (101, 67,  33),   # brown
    "notes":        (255, 255, 180),  # pale yellow
    "energy_drink": (0,   220, 100),  # bright green
    "money":        (50,  180, 50),   # green
    "food":         (255, 140, 50),   # orange
}

# Emoji-style label shown on the item (optional, purely visual)
COLLECTIBLE_LABELS = {
    "coffee":       "C",
    "notes":        "N",
    "energy_drink": "E",
    "money":        "$",
    "food":         "F",
}


class Collectible(pygame.sprite.Sprite):
    def __init__(self, kind):
        super().__init__()
        self.kind = kind

        color = COLLECTIBLE_COLORS.get(kind, YELLOW)
        self.image = pygame.Surface((28, 28), pygame.SRCALPHA)
        pygame.draw.circle(self.image, color, (14, 14), 14)

        # draw a small letter so items are distinguishable without art
        font = pygame.font.SysFont("Arial", 14, bold=True)
        label = font.render(COLLECTIBLE_LABELS.get(kind, "?"), True, BLACK)
        label_rect = label.get_rect(center=(14, 14))
        self.image.blit(label, label_rect)

        self.rect = self.image.get_rect()
        self.rect.x = random.randint(20, SCREEN_WIDTH - 48)
        self.rect.y = random.randint(20, SCREEN_HEIGHT - 48)

    def update(self):
        pass  # collectibles sit still until picked up


def spawn_random_collectible():
    """Pick a random resource type and create it at a random screen position."""
    kind = random.choice(list(COLLECTIBLE_COLORS.keys()))
    return Collectible(kind)
