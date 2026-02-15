#!/usr/bin/env python3
"""Generate pixel art sprite images for Dino Run."""

from PIL import Image, ImageDraw
import os

ASSETS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")
os.makedirs(ASSETS_DIR, exist_ok=True)

# Color palette
DINO_BODY = (83, 83, 83)
DINO_DARK = (53, 53, 53)
DINO_EYE = (255, 255, 255)
CACTUS_GREEN = (47, 100, 40)
CACTUS_LIGHT = (65, 130, 55)
CACTUS_DARK = (35, 75, 30)
BIRD_BODY = (80, 80, 90)
BIRD_DARK = (50, 50, 60)
BIRD_BEAK = (200, 140, 50)
GROUND_BROWN = (130, 110, 85)
GROUND_TAN = (160, 140, 110)
GROUND_DARK = (100, 85, 65)
TRANSPARENT = (0, 0, 0, 0)


def draw_pixel_block(draw, x, y, w, h, color):
    draw.rectangle([x, y, x + w - 1, y + h - 1], fill=color)


def create_dino_run1():
    img = Image.new("RGBA", (44, 48), TRANSPARENT)
    d = ImageDraw.Draw(img)
    # Head
    draw_pixel_block(d, 18, 0, 22, 4, DINO_BODY)
    draw_pixel_block(d, 16, 4, 26, 4, DINO_BODY)
    draw_pixel_block(d, 16, 8, 28, 4, DINO_BODY)
    draw_pixel_block(d, 32, 4, 6, 6, DINO_EYE)
    draw_pixel_block(d, 34, 6, 4, 4, DINO_DARK)
    draw_pixel_block(d, 16, 12, 28, 3, DINO_BODY)
    draw_pixel_block(d, 22, 15, 22, 3, DINO_BODY)
    draw_pixel_block(d, 24, 14, 18, 1, DINO_DARK)
    # Neck
    draw_pixel_block(d, 14, 18, 14, 4, DINO_BODY)
    draw_pixel_block(d, 12, 20, 14, 2, DINO_BODY)
    # Body
    draw_pixel_block(d, 8, 22, 22, 4, DINO_BODY)
    draw_pixel_block(d, 4, 26, 26, 4, DINO_BODY)
    draw_pixel_block(d, 4, 30, 24, 4, DINO_BODY)
    draw_pixel_block(d, 6, 34, 20, 2, DINO_BODY)
    # Arms
    draw_pixel_block(d, 24, 22, 4, 2, DINO_BODY)
    draw_pixel_block(d, 26, 24, 4, 2, DINO_BODY)
    draw_pixel_block(d, 28, 26, 4, 3, DINO_BODY)
    # Tail
    draw_pixel_block(d, 2, 22, 6, 3, DINO_BODY)
    draw_pixel_block(d, 0, 20, 6, 3, DINO_BODY)
    draw_pixel_block(d, 0, 18, 4, 3, DINO_DARK)
    # Legs
    draw_pixel_block(d, 10, 36, 6, 4, DINO_BODY)
    draw_pixel_block(d, 10, 40, 6, 4, DINO_BODY)
    draw_pixel_block(d, 10, 44, 8, 4, DINO_DARK)
    draw_pixel_block(d, 20, 36, 6, 4, DINO_BODY)
    draw_pixel_block(d, 22, 40, 4, 4, DINO_BODY)
    draw_pixel_block(d, 22, 44, 6, 4, DINO_DARK)
    img.save(os.path.join(ASSETS_DIR, "dino_run1.png"))


def create_dino_run2():
    img = Image.new("RGBA", (44, 48), TRANSPARENT)
    d = ImageDraw.Draw(img)
    # Head (same)
    draw_pixel_block(d, 18, 0, 22, 4, DINO_BODY)
    draw_pixel_block(d, 16, 4, 26, 4, DINO_BODY)
    draw_pixel_block(d, 16, 8, 28, 4, DINO_BODY)
    draw_pixel_block(d, 32, 4, 6, 6, DINO_EYE)
    draw_pixel_block(d, 34, 6, 4, 4, DINO_DARK)
    draw_pixel_block(d, 16, 12, 28, 3, DINO_BODY)
    draw_pixel_block(d, 22, 15, 22, 3, DINO_BODY)
    draw_pixel_block(d, 24, 14, 18, 1, DINO_DARK)
    # Neck
    draw_pixel_block(d, 14, 18, 14, 4, DINO_BODY)
    draw_pixel_block(d, 12, 20, 14, 2, DINO_BODY)
    # Body
    draw_pixel_block(d, 8, 22, 22, 4, DINO_BODY)
    draw_pixel_block(d, 4, 26, 26, 4, DINO_BODY)
    draw_pixel_block(d, 4, 30, 24, 4, DINO_BODY)
    draw_pixel_block(d, 6, 34, 20, 2, DINO_BODY)
    # Arms
    draw_pixel_block(d, 24, 22, 4, 2, DINO_BODY)
    draw_pixel_block(d, 26, 24, 4, 2, DINO_BODY)
    draw_pixel_block(d, 28, 26, 4, 3, DINO_BODY)
    # Tail
    draw_pixel_block(d, 2, 22, 6, 3, DINO_BODY)
    draw_pixel_block(d, 0, 20, 6, 3, DINO_BODY)
    draw_pixel_block(d, 0, 18, 4, 3, DINO_DARK)
    # Legs (swapped)
    draw_pixel_block(d, 10, 36, 6, 4, DINO_BODY)
    draw_pixel_block(d, 8, 40, 4, 4, DINO_BODY)
    draw_pixel_block(d, 6, 44, 6, 4, DINO_DARK)
    draw_pixel_block(d, 20, 36, 6, 4, DINO_BODY)
    draw_pixel_block(d, 20, 40, 6, 4, DINO_BODY)
    draw_pixel_block(d, 20, 44, 8, 4, DINO_DARK)
    img.save(os.path.join(ASSETS_DIR, "dino_run2.png"))


def create_dino_jump():
    img = Image.new("RGBA", (44, 48), TRANSPARENT)
    d = ImageDraw.Draw(img)
    # Head
    draw_pixel_block(d, 18, 0, 22, 4, DINO_BODY)
    draw_pixel_block(d, 16, 4, 26, 4, DINO_BODY)
    draw_pixel_block(d, 16, 8, 28, 4, DINO_BODY)
    draw_pixel_block(d, 32, 4, 6, 6, DINO_EYE)
    draw_pixel_block(d, 34, 6, 4, 4, DINO_DARK)
    draw_pixel_block(d, 16, 12, 28, 3, DINO_BODY)
    draw_pixel_block(d, 22, 15, 22, 3, DINO_BODY)
    draw_pixel_block(d, 24, 14, 18, 1, DINO_DARK)
    # Neck
    draw_pixel_block(d, 14, 18, 14, 4, DINO_BODY)
    draw_pixel_block(d, 12, 20, 14, 2, DINO_BODY)
    # Body
    draw_pixel_block(d, 8, 22, 22, 4, DINO_BODY)
    draw_pixel_block(d, 4, 26, 26, 4, DINO_BODY)
    draw_pixel_block(d, 4, 30, 24, 4, DINO_BODY)
    draw_pixel_block(d, 6, 34, 20, 2, DINO_BODY)
    # Arms
    draw_pixel_block(d, 24, 22, 4, 2, DINO_BODY)
    draw_pixel_block(d, 26, 24, 4, 2, DINO_BODY)
    draw_pixel_block(d, 28, 26, 4, 3, DINO_BODY)
    # Tail (raised)
    draw_pixel_block(d, 2, 21, 6, 3, DINO_BODY)
    draw_pixel_block(d, 0, 18, 6, 4, DINO_BODY)
    draw_pixel_block(d, 0, 16, 4, 3, DINO_DARK)
    # Both legs together
    draw_pixel_block(d, 10, 36, 6, 4, DINO_BODY)
    draw_pixel_block(d, 10, 40, 6, 4, DINO_BODY)
    draw_pixel_block(d, 10, 44, 8, 4, DINO_DARK)
    draw_pixel_block(d, 18, 36, 6, 4, DINO_BODY)
    draw_pixel_block(d, 18, 40, 6, 4, DINO_BODY)
    draw_pixel_block(d, 18, 44, 8, 4, DINO_DARK)
    img.save(os.path.join(ASSETS_DIR, "dino_jump.png"))


def create_dino_duck1():
    img = Image.new("RGBA", (58, 30), TRANSPARENT)
    d = ImageDraw.Draw(img)
    # Tail
    draw_pixel_block(d, 0, 2, 4, 3, DINO_DARK)
    draw_pixel_block(d, 2, 4, 6, 3, DINO_BODY)
    # Body
    draw_pixel_block(d, 6, 6, 30, 4, DINO_BODY)
    draw_pixel_block(d, 4, 10, 34, 6, DINO_BODY)
    draw_pixel_block(d, 6, 16, 28, 4, DINO_BODY)
    # Head
    draw_pixel_block(d, 32, 2, 22, 4, DINO_BODY)
    draw_pixel_block(d, 34, 6, 22, 4, DINO_BODY)
    draw_pixel_block(d, 34, 10, 24, 4, DINO_BODY)
    draw_pixel_block(d, 38, 14, 18, 3, DINO_BODY)
    draw_pixel_block(d, 48, 4, 5, 5, DINO_EYE)
    draw_pixel_block(d, 50, 5, 3, 3, DINO_DARK)
    draw_pixel_block(d, 40, 13, 16, 1, DINO_DARK)
    # Arms
    draw_pixel_block(d, 34, 16, 3, 3, DINO_BODY)
    draw_pixel_block(d, 36, 18, 3, 2, DINO_DARK)
    # Legs
    draw_pixel_block(d, 14, 20, 5, 4, DINO_BODY)
    draw_pixel_block(d, 14, 24, 5, 3, DINO_BODY)
    draw_pixel_block(d, 12, 27, 7, 3, DINO_DARK)
    draw_pixel_block(d, 26, 20, 5, 4, DINO_BODY)
    draw_pixel_block(d, 28, 24, 5, 3, DINO_BODY)
    draw_pixel_block(d, 28, 27, 7, 3, DINO_DARK)
    img.save(os.path.join(ASSETS_DIR, "dino_duck1.png"))


def create_dino_duck2():
    img = Image.new("RGBA", (58, 30), TRANSPARENT)
    d = ImageDraw.Draw(img)
    # Tail
    draw_pixel_block(d, 0, 2, 4, 3, DINO_DARK)
    draw_pixel_block(d, 2, 4, 6, 3, DINO_BODY)
    # Body
    draw_pixel_block(d, 6, 6, 30, 4, DINO_BODY)
    draw_pixel_block(d, 4, 10, 34, 6, DINO_BODY)
    draw_pixel_block(d, 6, 16, 28, 4, DINO_BODY)
    # Head
    draw_pixel_block(d, 32, 2, 22, 4, DINO_BODY)
    draw_pixel_block(d, 34, 6, 22, 4, DINO_BODY)
    draw_pixel_block(d, 34, 10, 24, 4, DINO_BODY)
    draw_pixel_block(d, 38, 14, 18, 3, DINO_BODY)
    draw_pixel_block(d, 48, 4, 5, 5, DINO_EYE)
    draw_pixel_block(d, 50, 5, 3, 3, DINO_DARK)
    draw_pixel_block(d, 40, 13, 16, 1, DINO_DARK)
    # Arms
    draw_pixel_block(d, 34, 16, 3, 3, DINO_BODY)
    draw_pixel_block(d, 36, 18, 3, 2, DINO_DARK)
    # Legs (swapped)
    draw_pixel_block(d, 14, 20, 5, 4, DINO_BODY)
    draw_pixel_block(d, 12, 24, 5, 3, DINO_BODY)
    draw_pixel_block(d, 10, 27, 7, 3, DINO_DARK)
    draw_pixel_block(d, 26, 20, 5, 4, DINO_BODY)
    draw_pixel_block(d, 26, 24, 5, 3, DINO_BODY)
    draw_pixel_block(d, 26, 27, 7, 3, DINO_DARK)
    img.save(os.path.join(ASSETS_DIR, "dino_duck2.png"))


def create_cactus_small():
    img = Image.new("RGBA", (18, 36), TRANSPARENT)
    d = ImageDraw.Draw(img)
    draw_pixel_block(d, 6, 2, 6, 34, CACTUS_GREEN)
    draw_pixel_block(d, 6, 2, 2, 34, CACTUS_DARK)
    draw_pixel_block(d, 10, 2, 2, 34, CACTUS_LIGHT)
    draw_pixel_block(d, 0, 12, 6, 4, CACTUS_GREEN)
    draw_pixel_block(d, 0, 8, 4, 4, CACTUS_GREEN)
    draw_pixel_block(d, 0, 8, 2, 4, CACTUS_LIGHT)
    draw_pixel_block(d, 0, 12, 2, 4, CACTUS_DARK)
    draw_pixel_block(d, 12, 18, 6, 4, CACTUS_GREEN)
    draw_pixel_block(d, 14, 14, 4, 4, CACTUS_GREEN)
    draw_pixel_block(d, 16, 14, 2, 4, CACTUS_LIGHT)
    draw_pixel_block(d, 12, 18, 2, 4, CACTUS_DARK)
    draw_pixel_block(d, 7, 0, 4, 2, CACTUS_DARK)
    draw_pixel_block(d, 5, 32, 8, 4, CACTUS_GREEN)
    draw_pixel_block(d, 5, 32, 2, 4, CACTUS_DARK)
    img.save(os.path.join(ASSETS_DIR, "cactus_small.png"))


def create_cactus_large():
    img = Image.new("RGBA", (26, 50), TRANSPARENT)
    d = ImageDraw.Draw(img)
    draw_pixel_block(d, 9, 2, 8, 48, CACTUS_GREEN)
    draw_pixel_block(d, 9, 2, 3, 48, CACTUS_DARK)
    draw_pixel_block(d, 14, 2, 3, 48, CACTUS_LIGHT)
    draw_pixel_block(d, 10, 0, 6, 2, CACTUS_DARK)
    draw_pixel_block(d, 0, 14, 9, 5, CACTUS_GREEN)
    draw_pixel_block(d, 0, 8, 5, 6, CACTUS_GREEN)
    draw_pixel_block(d, 0, 8, 2, 6, CACTUS_LIGHT)
    draw_pixel_block(d, 0, 14, 2, 5, CACTUS_DARK)
    draw_pixel_block(d, 1, 6, 3, 2, CACTUS_DARK)
    draw_pixel_block(d, 17, 24, 9, 5, CACTUS_GREEN)
    draw_pixel_block(d, 21, 18, 5, 6, CACTUS_GREEN)
    draw_pixel_block(d, 24, 18, 2, 6, CACTUS_LIGHT)
    draw_pixel_block(d, 17, 24, 2, 5, CACTUS_DARK)
    draw_pixel_block(d, 22, 16, 3, 2, CACTUS_DARK)
    draw_pixel_block(d, 8, 46, 10, 4, CACTUS_GREEN)
    draw_pixel_block(d, 8, 46, 3, 4, CACTUS_DARK)
    img.save(os.path.join(ASSETS_DIR, "cactus_large.png"))


def create_cactus_group():
    img = Image.new("RGBA", (50, 36), TRANSPARENT)
    d = ImageDraw.Draw(img)
    # Cactus 1 (left)
    draw_pixel_block(d, 4, 4, 5, 32, CACTUS_GREEN)
    draw_pixel_block(d, 4, 4, 2, 32, CACTUS_DARK)
    draw_pixel_block(d, 7, 4, 2, 32, CACTUS_LIGHT)
    draw_pixel_block(d, 5, 2, 3, 2, CACTUS_DARK)
    draw_pixel_block(d, 0, 14, 4, 4, CACTUS_GREEN)
    draw_pixel_block(d, 0, 10, 3, 4, CACTUS_GREEN)
    draw_pixel_block(d, 9, 18, 4, 4, CACTUS_GREEN)
    draw_pixel_block(d, 10, 14, 3, 4, CACTUS_GREEN)
    # Cactus 2 (center)
    draw_pixel_block(d, 18, 2, 6, 34, CACTUS_GREEN)
    draw_pixel_block(d, 18, 2, 2, 34, CACTUS_DARK)
    draw_pixel_block(d, 22, 2, 2, 34, CACTUS_LIGHT)
    draw_pixel_block(d, 19, 0, 4, 2, CACTUS_DARK)
    draw_pixel_block(d, 14, 12, 4, 4, CACTUS_GREEN)
    draw_pixel_block(d, 14, 8, 3, 4, CACTUS_GREEN)
    draw_pixel_block(d, 24, 20, 4, 4, CACTUS_GREEN)
    draw_pixel_block(d, 25, 16, 3, 4, CACTUS_GREEN)
    # Cactus 3 (right)
    draw_pixel_block(d, 34, 6, 5, 30, CACTUS_GREEN)
    draw_pixel_block(d, 34, 6, 2, 30, CACTUS_DARK)
    draw_pixel_block(d, 37, 6, 2, 30, CACTUS_LIGHT)
    draw_pixel_block(d, 35, 4, 3, 2, CACTUS_DARK)
    draw_pixel_block(d, 30, 18, 4, 3, CACTUS_GREEN)
    draw_pixel_block(d, 30, 14, 3, 4, CACTUS_GREEN)
    draw_pixel_block(d, 39, 22, 4, 4, CACTUS_GREEN)
    draw_pixel_block(d, 40, 18, 3, 4, CACTUS_GREEN)
    # Small extra
    draw_pixel_block(d, 44, 14, 4, 22, CACTUS_GREEN)
    draw_pixel_block(d, 44, 14, 2, 22, CACTUS_DARK)
    draw_pixel_block(d, 45, 12, 2, 2, CACTUS_DARK)
    img.save(os.path.join(ASSETS_DIR, "cactus_group.png"))


def create_bird1():
    img = Image.new("RGBA", (42, 30), TRANSPARENT)
    d = ImageDraw.Draw(img)
    # Body
    draw_pixel_block(d, 6, 14, 28, 5, BIRD_BODY)
    draw_pixel_block(d, 8, 12, 24, 2, BIRD_BODY)
    draw_pixel_block(d, 10, 19, 20, 3, BIRD_BODY)
    # Head
    draw_pixel_block(d, 32, 12, 6, 6, BIRD_BODY)
    draw_pixel_block(d, 34, 10, 4, 2, BIRD_BODY)
    draw_pixel_block(d, 38, 14, 4, 3, BIRD_BEAK)
    draw_pixel_block(d, 35, 12, 2, 2, DINO_EYE)
    # Tail
    draw_pixel_block(d, 2, 14, 4, 3, BIRD_BODY)
    draw_pixel_block(d, 0, 12, 4, 3, BIRD_DARK)
    # Wings UP
    draw_pixel_block(d, 12, 8, 18, 4, BIRD_BODY)
    draw_pixel_block(d, 14, 4, 14, 4, BIRD_BODY)
    draw_pixel_block(d, 16, 0, 10, 4, BIRD_DARK)
    draw_pixel_block(d, 12, 8, 18, 1, BIRD_DARK)
    # Feet
    draw_pixel_block(d, 18, 22, 2, 3, BIRD_DARK)
    draw_pixel_block(d, 24, 22, 2, 3, BIRD_DARK)
    img.save(os.path.join(ASSETS_DIR, "bird1.png"))


def create_bird2():
    img = Image.new("RGBA", (42, 30), TRANSPARENT)
    d = ImageDraw.Draw(img)
    # Body
    draw_pixel_block(d, 6, 8, 28, 5, BIRD_BODY)
    draw_pixel_block(d, 8, 6, 24, 2, BIRD_BODY)
    draw_pixel_block(d, 10, 13, 20, 3, BIRD_BODY)
    # Head
    draw_pixel_block(d, 32, 6, 6, 6, BIRD_BODY)
    draw_pixel_block(d, 34, 4, 4, 2, BIRD_BODY)
    draw_pixel_block(d, 38, 8, 4, 3, BIRD_BEAK)
    draw_pixel_block(d, 35, 6, 2, 2, DINO_EYE)
    # Tail
    draw_pixel_block(d, 2, 8, 4, 3, BIRD_BODY)
    draw_pixel_block(d, 0, 6, 4, 3, BIRD_DARK)
    # Wings DOWN
    draw_pixel_block(d, 12, 16, 18, 4, BIRD_BODY)
    draw_pixel_block(d, 14, 20, 14, 4, BIRD_BODY)
    draw_pixel_block(d, 16, 24, 10, 4, BIRD_DARK)
    draw_pixel_block(d, 12, 16, 18, 1, BIRD_DARK)
    # Feet
    draw_pixel_block(d, 20, 14, 2, 2, BIRD_DARK)
    draw_pixel_block(d, 26, 14, 2, 2, BIRD_DARK)
    img.save(os.path.join(ASSETS_DIR, "bird2.png"))


def create_ground():
    import random
    random.seed(42)
    img = Image.new("RGBA", (800, 20), TRANSPARENT)
    d = ImageDraw.Draw(img)
    draw_pixel_block(d, 0, 0, 800, 2, GROUND_DARK)
    draw_pixel_block(d, 0, 2, 800, 8, GROUND_BROWN)
    draw_pixel_block(d, 0, 10, 800, 10, GROUND_TAN)
    draw_pixel_block(d, 0, 5, 800, 1, GROUND_DARK)
    for bx in [15, 45, 78, 120, 155, 198, 230, 275, 310, 348,
               385, 420, 460, 498, 535, 570, 610, 645, 688, 720, 758, 790]:
        w = random.choice([3, 4, 5, 6])
        draw_pixel_block(d, bx, 0, w, 1, GROUND_DARK)
    for px, py in [(10, 8), (55, 7), (105, 9), (160, 11), (210, 15), (268, 13),
                   (320, 16), (375, 11), (428, 7), (480, 9), (535, 8), (590, 10),
                   (645, 8), (698, 9), (750, 7)]:
        size = random.choice([2, 3])
        color = random.choice([GROUND_DARK, GROUND_BROWN, (115, 95, 72)])
        draw_pixel_block(d, px, py, size, size, color)
    img.save(os.path.join(ASSETS_DIR, "ground.png"))


if __name__ == "__main__":
    create_dino_run1()
    create_dino_run2()
    create_dino_jump()
    create_dino_duck1()
    create_dino_duck2()
    create_cactus_small()
    create_cactus_large()
    create_cactus_group()
    create_bird1()
    create_bird2()
    create_ground()
    print("All sprites generated.")
