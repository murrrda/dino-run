"""Headless game environment with Gym-like interface for RL training."""

import random

import numpy as np

import config
from game.sprites import Dino, Obstacle


class DinoGameEnv:
    """RL environment wrapping the dino game.

    Actions: 0=run, 1=jump, 2=duck
    State:   8-float vector (see _get_state)
    """

    def __init__(self):
        self.dino = None
        self.obstacles = []
        self.speed = config.INITIAL_SPEED
        self.score = 0
        self.frame = 0
        self.next_spawn = 0
        self.done = False

    def reset(self):
        self.dino = Dino()
        self.obstacles = []
        self.speed = config.INITIAL_SPEED
        self.score = 0
        self.frame = 0
        self.next_spawn = random.randint(
            int(config.OBSTACLE_GAP_MIN), int(config.OBSTACLE_GAP_MAX)
        )
        self.done = False
        return self._get_state()

    def step(self, action):
        assert not self.done, "Call reset() before step()"

        # Apply action
        if action == 1:
            self.dino.jump()
            self.dino.unduck()
        elif action == 2:
            self.dino.duck()
        else:
            self.dino.unduck()

        # Update dino
        self.dino.update()

        # Update obstacles
        for obs in self.obstacles:
            obs.update(self.speed)

        # Remove offscreen obstacles
        self.obstacles = [o for o in self.obstacles if not o.is_offscreen()]

        # Spawn new obstacles
        self.next_spawn -= self.speed
        if self.next_spawn <= 0:
            self._spawn_obstacle()
            self.next_spawn = random.randint(
                int(config.OBSTACLE_GAP_MIN), int(config.OBSTACLE_GAP_MAX)
            )

        # Collision detection
        if self._check_collision():
            self.done = True
            return self._get_state(), config.REWARD_DEATH, True, {"score": self.score}

        # Increase speed
        self.speed = min(
            config.MAX_SPEED, self.speed + config.SPEED_INCREMENT
        )

        self.score += 1
        self.frame += 1

        return self._get_state(), config.REWARD_ALIVE, False, {"score": self.score}

    def _spawn_obstacle(self):
        x = config.SCREEN_WIDTH + 10
        if random.random() < 0.8:
            variant = random.randint(0, 2)
            self.obstacles.append(Obstacle(x, "cactus", variant))
        else:
            variant = random.randint(0, 1)
            self.obstacles.append(Obstacle(x, "bird", variant))

    def _check_collision(self):
        dx, dy, dw, dh = self.dino.get_rect()
        m = config.COLLISION_MARGIN
        dino_rect = (dx + m, dy + m, dw - 2 * m, dh - 2 * m)
        for obs in self.obstacles:
            ox, oy, ow, oh = obs.get_rect()
            obs_rect = (ox + m, oy + m, ow - 2 * m, oh - 2 * m)
            if _rects_overlap(dino_rect, obs_rect):
                return True
        return False

    def _get_state(self):
        """Return 8-float state vector, roughly normalized to [0, 1]."""
        dino = self.dino

        # Find nearest obstacle ahead of the dino
        nearest = None
        min_dx = float("inf")
        for obs in self.obstacles:
            dx = obs.x - dino.x
            if dx > -obs.width and dx < min_dx:
                min_dx = dx
                nearest = obs

        if nearest is not None:
            obs_dx = (nearest.x - dino.x) / config.SCREEN_WIDTH
            obs_y = nearest.y / config.GROUND_Y
            obs_w = nearest.width / config.CACTUS_GROUP_W
        else:
            obs_dx = 1.0
            obs_y = 1.0
            obs_w = 0.0

        state = np.array(
            [
                dino.y / config.GROUND_Y,
                dino.vel_y / abs(config.JUMP_VELOCITY) if config.JUMP_VELOCITY != 0 else 0.0,
                float(dino.is_jumping),
                float(dino.is_ducking),
                obs_dx,
                obs_y,
                obs_w,
                self.speed / config.MAX_SPEED,
            ],
            dtype=np.float32,
        )
        return state


def _rects_overlap(a, b):
    """AABB overlap test. Each rect is (x, y, w, h)."""
    ax, ay, aw, ah = a
    bx, by, bw, bh = b
    return ax < bx + bw and ax + aw > bx and ay < by + bh and ay + ah > by
