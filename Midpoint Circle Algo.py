# Q13: Write a Pygame program to draw a circle using the Midpoint Circle algorithm.

#solution
import pygame
import math

# =========================================================
# Function: midpoint_circle
# Purpose:
#   Computes all the points of a circle using the
#   Midpoint Circle Algorithm.
# Parameters:
#   center_x, center_y -> center of the circle
#   radius -> radius of the circle
# Returns:
#   A list of (x, y) points representing the circle
# =========================================================
def midpoint_circle(center_x, center_y, radius):
    x = 0
    y = radius
    decision_param = 1 - radius
    points = []

    # -----------------------------------------------------
    # Function: add_symmetric_points
    # Purpose:
    #   Takes one point (x, y) and generates 8 symmetric
    #   points around the circle using symmetry.
    #   This reduces computation by drawing only 1/8
    #   of the circle and mirroring the rest.
    # -----------------------------------------------------
    def add_symmetric_points(cx, cy, x, y):
        points.extend([
            (cx + x, cy + y),
            (cx - x, cy + y),
            (cx + x, cy - y),
            (cx - x, cy - y),
            (cx + y, cy + x),
            (cx - y, cy + x),
            (cx + y, cy - x),
            (cx - y, cy - x)
        ])

    # Loop through one octant of the circle
    while x <= y:
        add_symmetric_points(center_x, center_y, x, y)

        # Decision parameter determines next step
        if decision_param < 0:
            decision_param += 2 * x + 1
        else:
            y -= 1
            decision_param += 2 * (x - y) + 1

        x += 1

    return points


# =========================================================
# Main Program
# Purpose:
#   Initializes pygame and draws the circle on screen
# =========================================================
if __name__ == "__main__":

    # Colors
    WHITE = (255, 255, 255)
    BLACK = (0, 0, 0)

    # Screen settings
    WIDTH, HEIGHT = 800, 600
    PIXEL_SIZE = 1  # size of each pixel

    # Circle parameters
    center = (WIDTH // 2, HEIGHT // 2)
    radius = 250

    # Initialize pygame
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Midpoint Circle Algorithm")

    # Fill background
    screen.fill(WHITE)

    # Get circle points
    points = midpoint_circle(center[0], center[1], radius)

    # Draw each point as a small rectangle (pixel)
    for x, y in points:
        pygame.draw.rect(
            screen,
            BLACK,
            (x * PIXEL_SIZE, y * PIXEL_SIZE, PIXEL_SIZE, PIXEL_SIZE)
        )

    # Update display
    pygame.display.flip()

    # Main loop to keep window open
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT or (
                event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE
            ):
                running = False

    pygame.quit()