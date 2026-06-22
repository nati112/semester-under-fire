SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60
TITLE = "Semester Under Fire"

# Colors
WHITE = (255, 255, 255)
BLACK = (20, 20, 35)
RED = (220, 50, 50)
GREEN = (50, 200, 50)
BLUE = (70, 130, 220)
YELLOW = (255, 220, 0)
ORANGE = (255, 140, 0)
GRAY = (150, 150, 150)
LIGHT_GRAY = (210, 210, 210)
DARK_GRAY = (60, 60, 60)

# Player
PLAYER_SPEED = 5
PLAYER_LIVES = 3
PLAYER_SIZE = 40
MAX_PLAYER_SIZE = 64
INVINCIBLE_DURATION = 120   # frames of flicker after hit

# Backgrounds (fallback colors when image files are missing)
FALLBACK_BG_COLORS = [(20, 20, 35), (35, 18, 8), (8, 8, 40)]

# Bullets
BULLET_SPEED = 10
BULLET_COOLDOWN = 20        # frames between shots

# Collectibles
COLLECTIBLE_SPAWN_INTERVAL = 180   # frames between spawns
MAX_COLLECTIBLES_ON_SCREEN = 5

SCORE_PER_COLLECTIBLE = {
    "coffee": 10,
    "notes": 15,
    "energy_drink": 20,
    "money": 25,
    "food": 10,
}

# Enemies
PROFESSOR_SPEED = 2.0
MISSILE_SPEED = 4.0
DEADLINE_SPEED = 1.5
OFFICER_SPEED = 3.0
SCORE_PER_KILL = 20

# Levels
SCORE_PER_LEVEL = 100           # score needed to advance one level
ENEMY_SPAWN_INTERVAL_START = 120  # frames between spawns at level 1
ENEMY_SPAWN_INTERVAL_MIN = 40    # fastest possible spawn rate
SPEED_INCREASE_PER_LEVEL = 0.3   # extra speed added to enemies each level
