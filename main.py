from math import cos, pi, sin

import pygame

WIDTH = 800
HEIGHT = 500
ORBIT_RADIUS = 115
SQUARE_SIZE = 120
WAVE_DISTANCE = 230
ROTATION_SPEED = 1.4  # Radians per second
WAVE_SPEED = 2.0      # Radians per second

BLUE = (100, 100, 200)
RED = (200, 50, 50)
GREEN = (0, 150, 0)
YELLOW   = (200, 200, 100)
GRAY = (150, 150, 150)
BLACK = (25, 25, 25)
WHITE = (255, 255, 255)

TITLES = [
    "Cosine and sine form a circle",
    "Sine wave",
    "Amplitude and phase",
    "Orbiting point",
    "Rotating square",
    "Rotating square moving side to side",
]


def draw_text(screen, font, text, x, y, color=BLACK):
    image = font.render(text, True, color)
    screen.blit(image, image.get_rect(center=(x, y)))


def draw_axes(screen, font, origin_x, origin_y):
    pygame.draw.line(screen, GRAY, (35, origin_y), (WIDTH - 35, origin_y))
    pygame.draw.line(screen, GRAY, (origin_x, HEIGHT - 45), (origin_x, 70))
    draw_text(screen, font, "x", WIDTH - 23, origin_y)
    draw_text(screen, font, "y", origin_x, 60)


def circle_point(center_x, center_y, radius, angle):
    # Cosine moves the point sideways and sine moves it up or down.
    x = center_x + radius * cos(angle)
    # Pygame counts Y downwards, so subtract to make positive Y point up.
    y = center_y - radius * sin(angle)
    return x, y


def draw_circle(screen, center_x, center_y, radius):
    points = []
    # Take one sample per degree, then join the points into a closed line.
    for degree in range(360):
        angle = degree * pi / 180
        point = circle_point(center_x, center_y, radius, angle)
        points.append(point)
    pygame.draw.lines(screen, BLUE, True, points, 2)


def draw_wave(screen, center_y, amplitude, phase, offset, color):
    points = []
    for step in range(601):
        x = 60 + step
        # Spread two complete cycles (0 to 4*pi) over 600 screen pixels.
        angle = step * 4 * pi / 600
        # Phase shifts the input, while offset moves the output up or down.
        value = amplitude * sin(angle + phase) + offset
        y = center_y - value * 55  # One unit of wave height is 55 pixels.
        points.append((x, y))
    pygame.draw.lines(screen, color, False, points, 2)


def draw_square(screen, center_x, center_y, size, angle):
    # Define each corner relative to the center of the square.
    half = size / 2
    corners = [(-half, -half), (half, -half), (half, half), (-half, half)]
    rotated_corners = []
    for x, y in corners:
        # Rotate the offset first, then move it to the square's screen position.
        rotated_x = x * cos(angle) - y * sin(angle)
        rotated_y = x * sin(angle) + y * cos(angle)
        rotated_corners.append((center_x + rotated_x, center_y - rotated_y))

    # True connects the last corner back to the first, giving four sides.
    pygame.draw.lines(screen, BLUE, True, rotated_corners, 3)


def draw_demo(screen, font, task, elapsed):
    screen.fill(WHITE)
    center_x = WIDTH / 2
    center_y = HEIGHT / 2
    rotation = elapsed * ROTATION_SPEED
    draw_text(screen, font, f"{task}. {TITLES[task - 1]}", center_x, 34)

    if task == 1 or task == 4:
        draw_axes(screen, font, center_x, center_y)
        draw_circle(screen, center_x, center_y, ORBIT_RADIUS)
        angle = pi / 4
        if task == 4:
            angle = rotation
        x, y = circle_point(center_x, center_y, ORBIT_RADIUS, angle)
        if task == 1:
            pygame.draw.line(screen, RED, (center_x, center_y), (x, center_y), 3)
            pygame.draw.line(screen, GREEN, (x, center_y), (x, y), 3)
            draw_text(screen, font, "Horizontal: r * cos(angle)", 255, 425, RED)
            draw_text(screen, font, "Vertical: r * sin(angle)", 545, 425, GREEN)
        pygame.draw.circle(screen, RED, (x, y), 6)

    elif task == 2 or task == 3:
        draw_axes(screen, font, 60, center_y)
        for index, label in enumerate(("0", "pi", "2pi", "3pi", "4pi")):
            draw_text(screen, font, label, 60 + index * 150, center_y + 20)
        draw_wave(screen, center_y, 1, 0, 0, BLUE)
        draw_text(screen, font, "sin(x)", 725, 105, BLUE)
        if task == 3:
            draw_wave(screen, center_y, 2, 0, 0, RED)
            draw_wave(screen, center_y, 1, pi / 2, 0, GREEN)
            draw_wave(screen, center_y, 1, 0, 1, YELLOW)
            draw_text(screen, font, "2 * sin(x)", 725, 130, RED)
            draw_text(screen, font, "sin(x + pi/2)", 725, 155, GREEN)
            draw_text(screen, font, "sin(x) + 1", 725, 180, YELLOW)

    else:
        square_x = center_x
        if task == 6:
            # Sine varies between -1 and 1, so X stays within WAVE_DISTANCE.
            square_x = center_x + WAVE_DISTANCE * sin(elapsed * WAVE_SPEED)
        draw_square(screen, square_x, center_y, SQUARE_SIZE, rotation)
        pygame.draw.circle(screen, RED, (square_x, center_y), 3)

    draw_text(screen, font, "Press 1-6 to switch tasks", center_x, 470)


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Trigonometry Lab")
    font = pygame.font.Font(None, 24)
    clock = pygame.time.Clock()

    task = 1
    elapsed = 0
    running = True
    while running:
        # tick limits the frame rate and returns milliseconds since the last frame.
        elapsed = elapsed + clock.tick(60) / 1000
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.unicode in ("1", "2", "3", "4", "5", "6"):
                    task = int(event.unicode)
                    elapsed = 0

        draw_demo(screen, font, task, elapsed)
        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()
