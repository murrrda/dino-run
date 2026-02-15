"""Game sprite classes — pure Python, no Pygame dependency."""

import config


class Dino:
    """Player-controlled dinosaur."""

    def __init__(self):
        self.x = config.DINO_START_X
        self.y = config.GROUND_Y - config.DINO_HEIGHT
        self.vel_y = 0.0
        self.width = config.DINO_WIDTH
        self.height = config.DINO_HEIGHT
        self.is_jumping = False
        self.is_ducking = False
        self.run_frame = 0  # animation frame counter
        self.duck_frame = 0

    def jump(self):
        if not self.is_jumping:
            self.vel_y = config.JUMP_VELOCITY
            self.is_jumping = True
            self.is_ducking = False
            self._set_standing_hitbox()

    def duck(self):
        if not self.is_jumping:
            self.is_ducking = True
            self.width = config.DINO_DUCK_WIDTH
            self.height = config.DINO_DUCK_HEIGHT
            self.y = config.GROUND_Y - self.height

    def unduck(self):
        if self.is_ducking:
            self.is_ducking = False
            self._set_standing_hitbox()

    def _set_standing_hitbox(self):
        self.width = config.DINO_WIDTH
        self.height = config.DINO_HEIGHT
        self.y = config.GROUND_Y - self.height

    def update(self):
        if self.is_jumping:
            self.vel_y += config.GRAVITY
            self.y += self.vel_y
            if self.y >= config.GROUND_Y - config.DINO_HEIGHT:
                self.y = config.GROUND_Y - config.DINO_HEIGHT
                self.vel_y = 0.0
                self.is_jumping = False
                if self.is_ducking:
                    self.duck()  # re-apply duck hitbox after landing
        # Animation counters
        self.run_frame = (self.run_frame + 1) % 20
        self.duck_frame = (self.duck_frame + 1) % 20

    def get_rect(self):
        """Return (x, y, w, h) bounding box."""
        return (self.x, self.y, self.width, self.height)


class Obstacle:
    """Cactus or bird obstacle."""

    def __init__(self, x, kind, variant=0):
        self.x = x
        self.kind = kind  # "cactus" or "bird"
        self.variant = variant
        self.anim_frame = 0

        if kind == "cactus":
            if variant == 0:  # small
                self.width = config.CACTUS_SMALL_W
                self.height = config.CACTUS_SMALL_H
            elif variant == 1:  # large
                self.width = config.CACTUS_LARGE_W
                self.height = config.CACTUS_LARGE_H
            else:  # group
                self.width = config.CACTUS_GROUP_W
                self.height = config.CACTUS_GROUP_H
            self.y = config.GROUND_Y - self.height
        else:  # bird
            self.width = config.BIRD_W
            self.height = config.BIRD_H
            self.y = config.BIRD_HEIGHTS[variant % len(config.BIRD_HEIGHTS)]

    def update(self, speed):
        self.x -= speed
        self.anim_frame = (self.anim_frame + 1) % 20

    def get_rect(self):
        return (self.x, self.y, self.width, self.height)

    def is_offscreen(self):
        return self.x + self.width < 0
