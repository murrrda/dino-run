"""Pygame renderer — completely decoupled from game logic."""

import os

import pygame

import config

ASSETS_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "assets")


class GameRenderer:
    """Draws the game state using Pygame and sprite images."""

    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode(
            (config.SCREEN_WIDTH, config.SCREEN_HEIGHT)
        )
        pygame.display.set_caption("Dino Run")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont("monospace", 18)

        # Load sprites
        self.dino_run = [
            self._load("dino_run1.png"),
            self._load("dino_run2.png"),
        ]
        self.dino_jump = self._load("dino_jump.png")
        self.dino_duck = [
            self._load("dino_duck1.png"),
            self._load("dino_duck2.png"),
        ]

        self.cactus_imgs = {
            0: self._load("cactus_small.png"),
            1: self._load("cactus_large.png"),
            2: self._load("cactus_group.png"),
        }
        self.bird_imgs = [
            self._load("bird1.png"),
            self._load("bird2.png"),
        ]
        self.ground_img = self._load("ground.png")
        self.ground_x = 0

    def _load(self, name):
        path = os.path.join(ASSETS_DIR, name)
        try:
            return pygame.image.load(path).convert_alpha()
        except (pygame.error, FileNotFoundError):
            # Fallback: colored rectangle
            surf = pygame.Surface((32, 32), pygame.SRCALPHA)
            surf.fill((200, 50, 50, 255))
            return surf

    def draw(self, env, info_text=""):
        """Render one frame of the game. `env` is a DinoGameEnv instance."""
        self.screen.fill((255, 255, 255))

        # Ground
        self.ground_x -= env.speed
        if self.ground_x <= -config.SCREEN_WIDTH:
            self.ground_x = 0
        self.screen.blit(self.ground_img, (self.ground_x, config.GROUND_Y))
        self.screen.blit(
            self.ground_img, (self.ground_x + config.SCREEN_WIDTH, config.GROUND_Y)
        )

        # Dino
        dino = env.dino
        if dino.is_jumping:
            img = self.dino_jump
        elif dino.is_ducking:
            img = self.dino_duck[dino.duck_frame // 10]
        else:
            img = self.dino_run[dino.run_frame // 10]
        self.screen.blit(img, (dino.x, dino.y))

        # Obstacles
        for obs in env.obstacles:
            if obs.kind == "cactus":
                img = self.cactus_imgs.get(obs.variant, self.cactus_imgs[0])
            else:
                img = self.bird_imgs[obs.anim_frame // 10]
            self.screen.blit(img, (obs.x, obs.y))

        # HUD
        score_surf = self.font.render(
            f"Score: {env.score}  Speed: {env.speed:.1f}", True, (83, 83, 83)
        )
        self.screen.blit(score_surf, (config.SCREEN_WIDTH - score_surf.get_width() - 10, 10))

        if info_text:
            info_surf = self.font.render(info_text, True, (83, 83, 83))
            self.screen.blit(info_surf, (10, 10))

        pygame.display.flip()

    def tick(self, speed_mult=1.0):
        """Advance clock. Returns False if window was closed."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
        self.clock.tick(int(config.FPS * speed_mult))
        return True

    def get_keys(self):
        """Return set of currently pressed keys."""
        return pygame.key.get_pressed()

    def close(self):
        pygame.quit()
