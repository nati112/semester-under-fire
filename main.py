import pygame
import sys
from settings import *
from player import Player
from enemy import spawn_enemy_for_level
from collectible import spawn_random_collectible
from bullet import Bullet

# ── game states ──────────────────────────────────────────────────────────────
STATE_MENU = "menu"
STATE_PLAYING = "playing"
STATE_GAME_OVER = "game_over"


class Game:
    def __init__(self):
        pygame.init()
        pygame.mixer.init()

        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption(TITLE)
        self.clock = pygame.time.Clock()

        self.font_large = pygame.font.SysFont("Arial", 52, bold=True)
        self.font_medium = pygame.font.SysFont("Arial", 30)
        self.font_small = pygame.font.SysFont("Arial", 20)

        self.music_muted = False
        self._load_sounds()

        self.state = STATE_MENU
        self._setup_game()   # initialise all game objects

    # ── sound loading ─────────────────────────────────────────────────────────

    def _load_sounds(self):
        """
        Load audio files from assets/.
        If a file is missing we just skip it — game still runs without sound.
        """
        self.sound_shoot = self._try_load_sound("assets/shoot.wav")
        self.sound_collect = self._try_load_sound("assets/collect.wav")
        self.sound_hit = self._try_load_sound("assets/hit.wav")

        if self._try_load_music("assets/music.mp3"):
            pygame.mixer.music.play(-1)   # -1 = loop forever

    def _try_load_sound(self, path):
        try:
            return pygame.mixer.Sound(path)
        except Exception:
            return None

    def _try_load_music(self, path):
        try:
            pygame.mixer.music.load(path)
            return True
        except Exception:
            return False

    # ── game setup ────────────────────────────────────────────────────────────

    def _load_backgrounds(self):
        """Load one background image per level tier. Falls back to solid color if file missing."""
        paths = ["assets/bg_level1.jpg", "assets/bg_level2.jpg", "assets/bg_level3.jpg"]
        bgs = []
        for i, path in enumerate(paths):
            try:
                img = pygame.image.load(path).convert()
                bgs.append(pygame.transform.scale(img, (SCREEN_WIDTH, SCREEN_HEIGHT)))
            except Exception:
                surf = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
                surf.fill(FALLBACK_BG_COLORS[i])
                bgs.append(surf)
        return bgs

    def _setup_game(self):
        """Reset all objects to start a fresh game."""
        self.player = Player()
        self.level = 1
        self.backgrounds = self._load_backgrounds()
        self.current_bg = self.backgrounds[0]

        # sprite groups — each group holds related sprites for easy update/draw
        self.all_sprites = pygame.sprite.Group()
        self.enemies = pygame.sprite.Group()
        self.collectibles = pygame.sprite.Group()
        self.bullets = pygame.sprite.Group()

        self.all_sprites.add(self.player)

        self.enemy_spawn_timer = 0
        self.collectible_spawn_timer = 0

        # "DRAFTED!" flash shown after touching the Officer
        self.drafted_timer = 0

    # ── main loop ─────────────────────────────────────────────────────────────

    def run(self):
        while True:
            self.clock.tick(FPS)
            self._handle_events()
            self._update()
            self._draw()

    # ── event handling ────────────────────────────────────────────────────────

    def _handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if self.state == STATE_MENU:
                    if event.key == pygame.K_RETURN:
                        self._setup_game()
                        self.state = STATE_PLAYING

                elif self.state == STATE_PLAYING:
                    if event.key == pygame.K_SPACE:
                        self._shoot()
                    if event.key == pygame.K_m:
                        self._toggle_mute()

                elif self.state == STATE_GAME_OVER:
                    if event.key == pygame.K_r:
                        self._setup_game()
                        self.state = STATE_PLAYING
                    if event.key == pygame.K_RETURN:
                        self.state = STATE_MENU

    # ── shooting ──────────────────────────────────────────────────────────────

    def _shoot(self):
        if not self.player.can_shoot():
            return
        dx, dy = self.player.fire()
        bullet = Bullet(self.player.rect.centerx, self.player.rect.centery, dx, dy)
        self.bullets.add(bullet)
        self.all_sprites.add(bullet)
        if self.sound_shoot:
            self.sound_shoot.play()

    # ── music mute ────────────────────────────────────────────────────────────

    def _toggle_mute(self):
        self.music_muted = not self.music_muted
        if self.music_muted:
            pygame.mixer.music.pause()
        else:
            pygame.mixer.music.unpause()

    # ── update ────────────────────────────────────────────────────────────────

    def _update(self):
        if self.state != STATE_PLAYING:
            return

        self.player.update()

        for enemy in self.enemies:
            enemy.update(self.player.rect)

        self.bullets.update()
        self.collectibles.update()

        self._spawn_enemies()
        self._spawn_collectibles()
        self._check_collisions()
        self._check_level_up()

        if self.drafted_timer > 0:
            self.drafted_timer -= 1

        if self.player.is_dead():
            self.state = STATE_GAME_OVER

    def _spawn_enemies(self):
        self.enemy_spawn_timer += 1
        # enemies spawn faster at higher levels
        interval = max(ENEMY_SPAWN_INTERVAL_MIN,
                       ENEMY_SPAWN_INTERVAL_START - self.level * 10)
        if self.enemy_spawn_timer >= interval:
            self.enemy_spawn_timer = 0
            enemy = spawn_enemy_for_level(self.level)
            self.enemies.add(enemy)
            self.all_sprites.add(enemy)

    def _spawn_collectibles(self):
        self.collectible_spawn_timer += 1
        if self.collectible_spawn_timer >= COLLECTIBLE_SPAWN_INTERVAL:
            self.collectible_spawn_timer = 0
            if len(self.collectibles) < MAX_COLLECTIBLES_ON_SCREEN:
                item = spawn_random_collectible()
                self.collectibles.add(item)
                self.all_sprites.add(item)

    def _check_collisions(self):
        # player ↔ enemies
        hits = pygame.sprite.spritecollide(self.player, self.enemies, False)
        for enemy in hits:
            took_damage = self.player.take_hit()
            if took_damage:
                if self.sound_hit:
                    self.sound_hit.play()
                # show "DRAFTED!" if it was the Officer
                from enemy import Officer
                if isinstance(enemy, Officer):
                    self.drafted_timer = 90   # show for 1.5 seconds

        # bullets ↔ enemies
        bullet_hits = pygame.sprite.groupcollide(self.bullets, self.enemies, True, True)
        for _bullet, killed_enemies in bullet_hits.items():
            self.player.score += SCORE_PER_KILL * len(killed_enemies)

        # player ↔ collectibles
        collected = pygame.sprite.spritecollide(self.player, self.collectibles, True)
        for item in collected:
            self.player.collect(item.kind)
            if self.sound_collect:
                self.sound_collect.play()

    def _check_level_up(self):
        new_level = self.player.score // SCORE_PER_LEVEL + 1
        if new_level > self.level:
            self.level = new_level
            bg_index = min(self.level - 1, len(self.backgrounds) - 1)
            self.current_bg = self.backgrounds[bg_index]

    # ── drawing ───────────────────────────────────────────────────────────────

    def _draw(self):
        if self.state == STATE_PLAYING:
            self.screen.blit(self.current_bg, (0, 0))
        else:
            self.screen.fill(BLACK)

        if self.state == STATE_MENU:
            self._draw_menu()
        elif self.state == STATE_PLAYING:
            self._draw_game()
        elif self.state == STATE_GAME_OVER:
            self._draw_game_over()

        pygame.display.flip()

    # ── menu screen ───────────────────────────────────────────────────────────

    def _draw_menu(self):
        title = self.font_large.render(TITLE, True, YELLOW)
        self.screen.blit(title, title.get_rect(center=(SCREEN_WIDTH // 2, 150)))

        subtitle = self.font_medium.render("Israeli Student Survival Game", True, WHITE)
        self.screen.blit(subtitle, subtitle.get_rect(center=(SCREEN_WIDTH // 2, 220)))

        instructions = [
            "WASD / Arrow Keys  —  Move",
            "SPACE              —  Shoot paper ball",
            "M                  —  Mute / Unmute music",
            "",
            "Collect resources. Survive enemies.",
            "Dodge professors, missiles, and deadlines.",
            "Beware the officer — he'll draft you!",
            "",
            "Press  ENTER  to start",
        ]
        for i, line in enumerate(instructions):
            color = YELLOW if line.startswith("Press") else LIGHT_GRAY
            text = self.font_small.render(line, True, color)
            self.screen.blit(text, text.get_rect(center=(SCREEN_WIDTH // 2, 300 + i * 28)))

    # ── playing screen ────────────────────────────────────────────────────────

    def _draw_game(self):
        # draw everything except the player (player handles its own flicker)
        for sprite in self.all_sprites:
            if sprite is not self.player:
                self.screen.blit(sprite.image, sprite.rect)

        self.player.draw(self.screen)

        self._draw_hud()

        # "DRAFTED!" effect
        if self.drafted_timer > 0:
            drafted_text = self.font_large.render("DRAFTED!", True, RED)
            self.screen.blit(drafted_text,
                             drafted_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)))

    def _draw_hud(self):
        score_surf = self.font_medium.render(f"Score: {self.player.score}", True, WHITE)
        self.screen.blit(score_surf, (10, 10))

        lives_surf = self.font_medium.render(f"Lives: {self.player.lives}", True, RED)
        self.screen.blit(lives_surf, (10, 44))

        level_surf = self.font_medium.render(f"Level: {self.level}", True, YELLOW)
        self.screen.blit(level_surf, (10, 78))

        mute_label = "Music: OFF [M]" if self.music_muted else "Music: ON  [M]"
        mute_surf = self.font_small.render(mute_label, True, GRAY)
        self.screen.blit(mute_surf, (SCREEN_WIDTH - 150, 10))

    # ── game over screen ──────────────────────────────────────────────────────

    def _draw_game_over(self):
        over_surf = self.font_large.render("GAME OVER", True, RED)
        self.screen.blit(over_surf, over_surf.get_rect(center=(SCREEN_WIDTH // 2, 180)))

        score_surf = self.font_medium.render(
            f"Final Score: {self.player.score}", True, WHITE)
        self.screen.blit(score_surf, score_surf.get_rect(center=(SCREEN_WIDTH // 2, 270)))

        level_surf = self.font_medium.render(
            f"You reached Level {self.level}!", True, YELLOW)
        self.screen.blit(level_surf, level_surf.get_rect(center=(SCREEN_WIDTH // 2, 320)))

        restart_surf = self.font_small.render(
            "R — Play Again        ENTER — Main Menu", True, LIGHT_GRAY)
        self.screen.blit(restart_surf,
                         restart_surf.get_rect(center=(SCREEN_WIDTH // 2, 410)))


# ── entry point ───────────────────────────────────────────────────────────────

if __name__ == "__main__":
    game = Game()
    game.run()
