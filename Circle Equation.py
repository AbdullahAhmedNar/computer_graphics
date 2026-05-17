# Q10: Write a Pygame program to draw a circle using the basic circle equation.**

#solution
import pygame
import math

# Color settings
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

# Logical screen settings
WIDTH, HEIGHT = 800, 600  # Logical resolution in pixels
PIXEL_SIZE = 1  # Size of each logical pixel on screen


def draw_circle(screen, center_x, center_y, radius):
    # Clear the screen with white color
    screen.fill(WHITE)

    # Draw the circle using the basic circle equation:
    # (x - xc)^2 + (y - yc)^2 = r^2
    for x in range(center_x - radius, center_x + radius + 1):
        dx = x - center_x
        square_term = radius**2 - dx**2

        # Make sure the value under the square root is non-negative
        if square_term < 0:
            continue  # Skip invalid points due to floating-point errors

        dy = math.sqrt(square_term)
        y1 = round(center_y - dy)  # Top point
        y2 = round(center_y + dy)  # Bottom point

        # Make sure points are within logical screen bounds
        if 0 <= x < WIDTH and 0 <= y1 < HEIGHT:
            pygame.draw.rect(
                screen, BLACK, (x * PIXEL_SIZE, y1 * PIXEL_SIZE, PIXEL_SIZE, PIXEL_SIZE)
            )

        if 0 <= x < WIDTH and 0 <= y2 < HEIGHT:
            pygame.draw.rect(
                screen, BLACK, (x * PIXEL_SIZE, y2 * PIXEL_SIZE, PIXEL_SIZE, PIXEL_SIZE)
            )

    # Update the display
    pygame.display.flip()


if __name__ == "__main__":
    # Circle parameters
    radius = 250
    center = (WIDTH // 2, HEIGHT // 2)

    # Initialize Pygame
    pygame.init()
    screen = pygame.display.set_mode((WIDTH * PIXEL_SIZE, HEIGHT * PIXEL_SIZE))
    pygame.display.set_caption("Circle Drawing Using Basic Equation")

    # Draw the circle
    draw_circle(screen, *center, radius)

    # Main loop to keep the window open
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT or (
                event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE
            ):
                running = False

    # Quit Pygame
    pygame.quit()
