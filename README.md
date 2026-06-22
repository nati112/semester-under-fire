# **Semester Under Fire**

A 2D survival game where you play an Israeli student trying to survive campus life —
dodge angry professors, incoming missiles, looming deadlines, and the occasional military officer,
while collecting coffee, money, food, and study notes to rack up your score.

## Installation

```
pip install pygame
```

## How to Run

```
python main.py
```

## How to Play

| Key | Action |
|-----|--------|
| WASD / Arrow Keys | Move |
| SPACE | Shoot a paper ball |
| M | Mute / Unmute music |
| R (Game Over screen) | Play again |
| ENTER | Start / Return to menu |

**Goal:** survive as long as possible. Collect resources to gain score. Shoot enemies for bonus points.
Every 100 points = new level (enemies get faster).

## Code Structure

```
main.py         — Game class: loop, screens, spawn, collision
player.py       — Player: movement, flicker, shooting, lives
enemy.py        — Professor, Missile, Deadline, Officer + factory
collectible.py  — Coffee, Notes, EnergyDrink, Money, Food
bullet.py       — Paper ball projectile
settings.py     — All constants (speeds, sizes, colors, scores)
assets/         — Images and sound files (add your own here)
README.md       — This file
```

## Dependencies

- Python 3.x
- pygame

## Credits

Created by Nati, Itai, and Noa — Ruppin Academic Center, Introduction to Computer Engineering, 2025–2026.
