import pygame
import random
import colorsys
import math
from pathlib import Path

# Initialize Pygame
pygame.init()
# Custom arcade font location
# Project directories
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Custom arcade font location
FONT_PATH = (
    PROJECT_DIR
    / "assets"
    / "fonts"
    / "PressStart2P-Regular.ttf"
)

# Artwork export directory
ARTWORK_DIR = PROJECT_DIR / "artwork"
ARTWORK_DIR.mkdir(parents=True, exist_ok=True)

# Artwork export directory
ARTWORK_DIR = PROJECT_DIR / "artwork"
ARTWORK_DIR.mkdir(parents=True, exist_ok=True)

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

# Circular RGB color wheel
def create_color_wheel(radius):
    diameter = radius * 2

    wheel = pygame.Surface(
        (diameter, diameter),
        pygame.SRCALPHA
    )

    for y in range(diameter):
        for x in range(diameter):

            dx = x - radius
            dy = y - radius

            distance = math.sqrt(dx**2 + dy**2)

            if distance <= radius:

                # Calculate hue from the angle
                hue = (
                    math.atan2(-dy, dx) / (2 * math.pi)
                ) % 1.0

                # Calculate saturation from distance
                saturation = distance / radius

                # Convert HSV to RGB
                rgb = colorsys.hsv_to_rgb(
                    hue, saturation, 1.0
                )

                color = tuple(
                    int(channel * 255)
                    for channel in rgb
                )

                wheel.set_at((x, y), (*color, 255))

    return wheel

# Custom retro arcade fonts
if FONT_PATH.exists():
    title_font = pygame.font.Font(str(FONT_PATH), 24)
    toolbar_font = pygame.font.Font(str(FONT_PATH), 10)
    small_font = pygame.font.Font(str(FONT_PATH), 10)
    brush_picker_font = pygame.font.Font(str(FONT_PATH), 7)
else:
    title_font = pygame.font.Font(None, 32)
    toolbar_font = pygame.font.Font(None, 20)
    small_font = pygame.font.Font(None, 20)
    brush_picker_font = pygame.font.Font(None, 16)
toolbar_font = pygame.font.Font(str(FONT_PATH), 10)
small_font = pygame.font.Font(str(FONT_PATH), 10)
brush_picker_font = pygame.font.Font(str(FONT_PATH), 7)

# Main drawing area
canvas = pygame.Rect(30, 175, 940, 495)

# Canvas gradient colors: purple to deep blue
canvas_gradient = vertical_gradient(
    canvas.width,
    canvas.height,
    (43, 10, 70),
    (8, 24, 55)
)

# Erase artwork using a transparent mask
def erase_segment(surface, start, end, size):
    radius = max(size // 2, 1)
    stamp_size = radius * 2 + 1

    # Create a mask that preserves pixels outside the eraser circle
    eraser_stamp = pygame.Surface(
        (stamp_size, stamp_size),
        pygame.SRCALPHA
    )

    eraser_stamp.fill((255, 255, 255, 255))

    # Make the circle completely transparent
    pygame.draw.circle(
        eraser_stamp,
        (0, 0, 0, 0),
        (radius, radius),
        radius
    )

    # Calculate points along the eraser movement
    dx = end[0] - start[0]
    dy = end[1] - start[1]

    distance = math.hypot(dx, dy)
    spacing = max(radius * 0.5, 1)
    steps = max(int(distance / spacing), 1)

    for step in range(steps + 1):
        amount = step / steps

        x = round(start[0] + dx * amount)
        y = round(start[1] + dy * amount)

        # Multiply the artwork by the eraser mask
        surface.blit(
            eraser_stamp,
            (x - radius, y - radius),
            special_flags=pygame.BLEND_RGBA_MULT
        )

    # Draw using the selected brush style
def draw_brush_stroke(surface, start, end, color, size, style):
        dx = end[0] - start[0]
        dy = end[1] - start[1]
        distance = math.hypot(dx, dy)

        if style == "SMOOTH":
            pygame.draw.line(surface, color, start, end, size)
            pygame.draw.circle(surface, color, start, size // 2)
            pygame.draw.circle(surface, color, end, size // 2)

        elif style == "SQUARE":
            spacing = max(size * 0.4, 1)
            steps = max(int(distance / spacing), 1)

            for step in range(steps + 1):
                amount = step / steps

                x = round(start[0] + dx * amount)
                y = round(start[1] + dy * amount)

                square = pygame.Rect(
                    x - size // 2,
                    y - size // 2,
                    size,
                    size
                )

                pygame.draw.rect(surface, color, square)

        elif style == "SCRATCHY":
            spacing = max(size * 0.4, 1)
            steps = max(int(distance / spacing), 1)

            for step in range(steps + 1):
                amount = step / steps

                x = start[0] + dx * amount
                y = start[1] + dy * amount

                for _ in range(2):
                    offset_x = random.uniform(-size / 2, size / 2)
                    offset_y = random.uniform(-size / 2, size / 2)

                    length = random.uniform(size * 0.5, size * 1.5)
                    angle = random.uniform(0, math.pi * 2)

                    scratch_start = (
                        round(x + offset_x),
                        round(y + offset_y)
                    )

                    scratch_end = (
                        round(x + offset_x + math.cos(angle) * length),
                        round(y + offset_y + math.sin(angle) * length)
                    )

                    pygame.draw.line(
                        surface,
                        color,
                        scratch_start,
                        scratch_end,
                        random.choice([1, 1, 2])
                    )

# Transparent layer for user artwork
drawing_surface = pygame.Surface(
    (canvas.width, canvas.height),
    pygame.SRCALPHA
)

# Brush settings
brush_color = CYAN
brush_size = 8

# Eraser settings
eraser_mode = False

# Custom brush and eraser size settings
size_picker_open = False
size_input_active = False
size_input_text = str(brush_size)

MIN_BRUSH_SIZE = 1
MAX_BRUSH_SIZE = 100

# Brush-size input panel
size_picker_panel = pygame.Rect(365, 180, 270, 130)
size_input_rect = pygame.Rect(425, 235, 150, 40)

# Brush style settings
brush_style = "SMOOTH"

brush_style_options = [
    "SMOOTH",
    "SQUARE",
    "SCRATCHY"
]

brush_picker_open = False

brush_picker_panel = pygame.Rect(315, 180, 370, 110)

brush_style_rects = [
    pygame.Rect(330 + i * 112, 230, 105, 42)
    for i in range(len(brush_style_options))
]

# Drawing state
is_drawing = False
last_pos = None

# Color picker settings
color_wheel_radius = 100

color_wheel = create_color_wheel(
    color_wheel_radius
)

selected_color = CYAN

# Color picker interface
color_picker_open = False

color_picker_panel = pygame.Rect(330, 190, 340, 320)

color_wheel_rect = pygame.Rect(
    450, 245,
    color_wheel_radius * 2,
    color_wheel_radius * 2
)

color_preview_rect = pygame.Rect(365, 280, 55, 55)

close_button_rect = pygame.Rect(620, 205, 30, 30)

# Animated starfield
stars = []

for _ in range(90):
    stars.append({
        "x": random.randint(canvas.left + 8, canvas.right - 8),
        "y": random.randint(canvas.top + 8, canvas.bottom - 8),
        "speed": random.uniform(0.3, 1.3),
        "radius": random.choice([1, 1, 1, 2]),
        "color": random.choice([
            (65, 60, 105),
            (75, 70, 130),
            (55, 90, 125),
            (120, 55, 100)
        ])
    })
# Toolbar item positions and colors
toolbar_items = [
    ("BRUSH", 190, PINK),
    ("COLOR", 350, YELLOW),
    ("SIZE", 510, CYAN),
    ("ERASER", 670, PINK),
    ("SAVE", 830, YELLOW),
]

clock = pygame.time.Clock()
running = True


while running:
    # Handle events
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        # Handle left mouse clicks
        elif (
            event.type == pygame.MOUSEBUTTONDOWN
            and event.button == 1
        ):

            # Toggle eraser mode
            if pygame.Rect(670, 109, 140, 42).collidepoint(event.pos):
                eraser_mode = not eraser_mode
                color_picker_open = False
                size_picker_open = False
                brush_picker_open = False

            # Open color picker
            elif pygame.Rect(350, 109, 140, 42).collidepoint(event.pos):
                color_picker_open = True
                size_picker_open = False
                brush_picker_open = False

            # Open size picker
            elif pygame.Rect(510, 109, 140, 42).collidepoint(event.pos):
                size_picker_open = not size_picker_open
                size_input_active = False
                size_input_text = str(brush_size)
                color_picker_open = False
                brush_picker_open = False

            # Open brush-style picker
            elif pygame.Rect(190, 109, 140, 42).collidepoint(event.pos):
                brush_picker_open = not brush_picker_open
                color_picker_open = False
                size_picker_open = False

            # Save artwork as PNG
            elif pygame.Rect(830, 109, 140, 42).collidepoint(event.pos):

                # Create a transparent export surface
                export_surface = pygame.Surface(
                    (canvas.width, canvas.height),
                    pygame.SRCALPHA
                )

                # Add the canvas gradient
                export_surface.blit(
                    canvas_gradient,
                    (0, 0)
                )

                # Add the current starfield
                for star in stars:
                    star_position = (
                        int(star["x"] - canvas.left),
                        int(star["y"] - canvas.top)
                    )

                    pygame.draw.circle(
                        export_surface,
                        star["color"],
                        star_position,
                        star["radius"]
                    )

                # Add the user's artwork
                export_surface.blit(
                    drawing_surface,
                    (0, 0)
                )

                # Save the PNG file
                export_path = ARTWORK_DIR / "neon_canvas.png"

                pygame.image.save(
                    export_surface,
                    str(export_path)
                )

                print(f"Artwork saved successfully: {export_path}")

            # Handle color picker
            elif color_picker_open:

                if close_button_rect.collidepoint(event.pos):
                    color_picker_open = False

                elif color_wheel_rect.collidepoint(event.pos):
                    wheel_x = event.pos[0] - color_wheel_rect.x
                    wheel_y = event.pos[1] - color_wheel_rect.y

                    wheel_pixel = color_wheel.get_at(
                        (wheel_x, wheel_y)
                    )

                    if wheel_pixel.a > 0:
                        selected_color = wheel_pixel[:3]
                        brush_color = selected_color

            # Handle brush-style selections
            elif brush_picker_open:

                selected_style = None

                for style, rect in zip(
                    brush_style_options,
                    brush_style_rects
                ):
                    if rect.collidepoint(event.pos):
                        selected_style = style
                        break

                if selected_style is not None:
                    brush_style = selected_style
                    brush_picker_open = False

                elif not brush_picker_panel.collidepoint(event.pos):
                    brush_picker_open = False

            # Handle brush-size input
            elif size_picker_open:

                if size_input_rect.collidepoint(event.pos):
                    size_input_text = ""
                    size_input_active = True

                elif not size_picker_panel.collidepoint(event.pos):
                    size_picker_open = False
                    size_input_active = False
            
            # Start drawing or erasing
            elif canvas.collidepoint(event.pos):

                is_drawing = True

                last_pos = (
                    event.pos[0] - canvas.left,
                    event.pos[1] - canvas.top
                )

                if eraser_mode:
                    erase_segment(
                        drawing_surface,
                        last_pos,
                        last_pos,
                        brush_size
                    )
                else:
                    draw_brush_stroke(
                        drawing_surface,
                        last_pos,
                        last_pos,
                        brush_color,
                        brush_size,
                        brush_style
                    )
        # Handle keyboard input for brush size
        elif (
            event.type == pygame.KEYDOWN
            and size_picker_open
            and size_input_active
        ):

            if event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                if size_input_text:
                    brush_size = max(
                        MIN_BRUSH_SIZE,
                        min(int(size_input_text), MAX_BRUSH_SIZE)
                    )

                size_input_text = str(brush_size)
                size_input_active = False

            elif event.key == pygame.K_BACKSPACE:
                size_input_text = size_input_text[:-1]

            elif event.key == pygame.K_ESCAPE:
                size_input_text = str(brush_size)
                size_input_active = False

            elif event.unicode.isdigit() and len(size_input_text) < 3:
                size_input_text += event.unicode
                
        # Continue drawing or erasing
        elif event.type == pygame.MOUSEMOTION and is_drawing:

            if canvas.collidepoint(event.pos):

                current_pos = (
                    event.pos[0] - canvas.left,
                    event.pos[1] - canvas.top
                )

                if last_pos is not None:

                    if eraser_mode:
                        erase_segment(
                            drawing_surface,
                            last_pos,
                            current_pos,
                            brush_size
                        )
                    else:
                        draw_brush_stroke(
                            drawing_surface,
                            last_pos,
                            current_pos,
                            brush_color,
                            brush_size,
                            brush_style
                        )

                else:
                    if eraser_mode:
                        erase_segment(
                            drawing_surface,
                            current_pos,
                            current_pos,
                            brush_size
                        )
                    else:
                        draw_brush_stroke(
                            drawing_surface,
                            current_pos,
                            current_pos,
                            brush_color,
                            brush_size,
                            brush_style
                        )

                last_pos = current_pos

            else:
                last_pos = None

        # Stop drawing when mouse is released
        elif (
            event.type == pygame.MOUSEBUTTONUP
            and event.button == 1
        ):
            is_drawing = False
            last_pos = None

    # Background
    screen.fill(BACKGROUND)

    # Header panel
    pygame.draw.rect(
        screen, PANEL, (20, 15, 960, 70), border_radius=8
    )
    pygame.draw.rect(
        screen, CYAN, (20, 15, 960, 70), 2, border_radius=8
    )

    # Application title
    title = title_font.render("NEON CANVAS", True, CYAN)
    screen.blit(title, (38, 24))

    # Small header subtitle
    subtitle = small_font.render(
        "ART STATION", True, PINK
    )
    screen.blit(subtitle, (680, 42))

    # Toolbar background
    pygame.draw.rect(
        screen, PANEL, (20, 100, 960, 60), border_radius=8
    )
    pygame.draw.rect(
        screen, PINK, (20, 100, 960, 60), 2, border_radius=8
    )

    # Draw glowing toolbar buttons
    mouse_pos = pygame.mouse.get_pos()

    for label, x, color in toolbar_items:
        button_rect = pygame.Rect(x, 109, 140, 42)

        # Check if the mouse is hovering over the button
        hovered = button_rect.collidepoint(mouse_pos)

        active = label == "ERASER" and eraser_mode

        # glow effect when hovering
        if hovered or active:
            glow_surface = pygame.Surface(
                (button_rect.width + 30, button_rect.height + 30),
                pygame.SRCALPHA
            )

            glow_rect = pygame.Rect(
                15, 15,
                button_rect.width,
                button_rect.height
            )

            # Draw several transparent outlines
            for size, alpha in [(20, 25), (12, 45), (4, 70)]:
                pygame.draw.rect(
                    glow_surface,
                    (*color, alpha),
                    glow_rect.inflate(size, size),
                    4,
                    border_radius=10
                )

            screen.blit(
                glow_surface,
                (button_rect.x - 15, button_rect.y - 15)
            )

        # Change button appearance on hover
        if hovered or active:
            button_fill = (55, 30, 75)
            button_color = tuple(
                min(255, channel + 35) for channel in color
            )
        else:
            button_fill = BACKGROUND
            button_color = color

        # Draw button background and border
        pygame.draw.rect(
            screen,
            button_fill,
            button_rect,
            border_radius=6
        )
            
        pygame.draw.rect(
            screen,
            button_color,
            button_rect,
            2,
            border_radius=6
        )

        # Draw button text
        text = toolbar_font.render(
            label,
            True,
            button_color
        )

        text_rect = text.get_rect(center=button_rect.center)
        screen.blit(text, text_rect)

    # Drawing canvas with gradient
    screen.blit(canvas_gradient, canvas.topleft)

    # Animate and draw stars
    for star in stars:
        star["y"] += star["speed"]

        # Reset stars when they reach the bottom
        if star["y"] > canvas.bottom - 8:
            star["y"] = canvas.top + 8
            star["x"] = random.randint(
                canvas.left + 8,
                canvas.right - 8
            )

        # Draw each star
        pygame.draw.circle(
            screen,
            star["color"],
            (int(star["x"]), int(star["y"])),
            star["radius"]
       )

    # Display user artwork over the animated background
    screen.blit(drawing_surface, canvas.topleft)

    # Draw canvas border on top
    pygame.draw.rect(
        screen, CYAN, canvas, 2, border_radius=8
    )

    # Display color picker panel
    if color_picker_open:

        # Panel background
        pygame.draw.rect(
            screen,
            PANEL,
            color_picker_panel,
            border_radius=12
        )

        # Neon panel border
        pygame.draw.rect(
            screen,
            CYAN,
            color_picker_panel,
            2,
            border_radius=12
        )

        # Panel title
        picker_title = toolbar_font.render(
            "COLOR PICKER",
            True,
            CYAN
        )

        screen.blit(
            picker_title,
            (370, 210)
        )

        # Display color wheel
        screen.blit(
            color_wheel,
            color_wheel_rect.topleft
        )

        # Current color preview
        pygame.draw.rect(
            screen,
            selected_color,
            color_preview_rect,
            border_radius=6
        )

        pygame.draw.rect(
            screen,
            WHITE,
            color_preview_rect,
            2,
            border_radius=6
        )

        # Close button
        pygame.draw.rect(
            screen,
            PINK,
            close_button_rect,
            border_radius=5
        )

        close_text = small_font.render(
            "X",
            True,
            WHITE
        )

        screen.blit(
            close_text,
            close_text.get_rect(
                center=close_button_rect.center
            )
        )

    # Display brush-style picker
    if brush_picker_open:

        pygame.draw.rect(
            screen,
            PANEL,
            brush_picker_panel,
            border_radius=10
        )

        pygame.draw.rect(
            screen,
            PINK,
            brush_picker_panel,
            2,
            border_radius=10
        )

        # Panel title
        style_title = small_font.render(
            "SELECT BRUSH STYLE",
            True,
            CYAN
        )

        screen.blit(style_title, (335, 195))

        # Draw style selection buttons
        for style, rect in zip(
            brush_style_options,
            brush_style_rects
        ):
            selected = style == brush_style

            button_color = PINK if selected else WHITE
            button_fill = (55, 30, 75) if selected else BACKGROUND

            pygame.draw.rect(
                screen,
                button_fill,
                rect,
                border_radius=5
            )

            pygame.draw.rect(
                screen,
                button_color,
                rect,
                2,
                border_radius=5
            )

            style_text = brush_picker_font.render(
                style,
                True,
                button_color
            )

            screen.blit(
                style_text,
                style_text.get_rect(center=rect.center)
            )
            
    # Display custom brush-size input panel
    if size_picker_open:

        # Panel background
        pygame.draw.rect(
            screen,
            PANEL,
            size_picker_panel,
            border_radius=10
        )

        # Panel border
        pygame.draw.rect(
            screen,
            CYAN,
            size_picker_panel,
            2,
            border_radius=10
        )

        # Panel title
        size_title = small_font.render(
            "BRUSH / ERASER SIZE",
            True,
            CYAN
        )

        screen.blit(
            size_title,
            size_title.get_rect(
                center=(500, 207)
            )
        )

        # Input field background
        pygame.draw.rect(
            screen,
            BACKGROUND,
            size_input_rect,
            border_radius=5
        )

        # Highlight the field when active
        input_border = PINK if size_input_active else WHITE

        pygame.draw.rect(
            screen,
            input_border,
            size_input_rect,
            2,
            border_radius=5
        )

        # Display typed size
        size_text = small_font.render(
            size_input_text,
            True,
            WHITE
        )

        screen.blit(
            size_text,
            size_text.get_rect(
                center=size_input_rect.center
            )
        )

        # Instructions
        instruction_text = brush_picker_font.render(
            "TYPE 1-100 AND PRESS ENTER",
            True,
            YELLOW
        )

        screen.blit(
            instruction_text,
            instruction_text.get_rect(
                center=(500, 285)
            )
        )

    # Update display
    pygame.display.flip()
    clock.tick(60)

# Shut down Pygame
pygame.quit() 