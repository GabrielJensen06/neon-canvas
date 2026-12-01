import pygame
import random
from pathlib import Path

# Initialize Pygame
pygame.init()
# Custom arcade font location
FONT_PATH = (
    Path(__file__).resolve().parent.parent
    / "assets"
    / "fonts"
    / "PressStart2P-Regular.ttf"
)

# Window settings
WIDTH = 1000
HEIGHT = 700

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("NEON CANVAS - Retro Arcade")

# Retro arcade color palette
BACKGROUND = (13, 8, 30)
PANEL = (27, 14, 52)
CYAN = (0, 245, 255)
PINK = (255, 45, 170)
YELLOW = (255, 220, 80)
WHITE = (245, 240, 255)

# vertical color gradient
def vertical_gradient(width, height, start_color, end_color):
    gradient = pygame.Surface((width, height), pygame.SRCALPHA)

    for y in range(height):
        ratio = y / max(height - 1, 1)

        color = tuple(
            int(start_color[i] +
                (end_color[i] - start_color[i]) * ratio)
            for i in range(3)
        )

        pygame.draw.line(
            gradient,
            color,
            (0, y),
            (width, y)
        )

    # Keep the canvas corners rounded
    mask = pygame.Surface((width, height), pygame.SRCALPHA)
    pygame.draw.rect(
        mask,
        (255, 255, 255, 255),
        mask.get_rect(),
        border_radius=8
    )
    gradient.blit(mask, (0, 0), special_flags=pygame.BLEND_RGBA_MULT)

    return gradient

# Custom retro arcade fonts
title_font = pygame.font.Font(str(FONT_PATH), 24)
toolbar_font = pygame.font.Font(str(FONT_PATH), 10)
message_font = pygame.font.Font(str(FONT_PATH), 12)
small_font = pygame.font.Font(str(FONT_PATH), 10)

# Main drawing area
canvas = pygame.Rect(30, 175, 940, 495)

# Canvas gradient colors: purple to deep blue
canvas_gradient = vertical_gradient(
    canvas.width,
    canvas.height,
    (43, 10, 70),
    (8, 24, 55)
)