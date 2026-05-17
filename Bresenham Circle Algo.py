# Q12: Write a Pygame program to draw a circle using Bresenham’s circle drawing algorithm.

#solution
import pygame

# =========================================================
# Function: bresenham_circle
# Purpose:
#   Compute circle points using Bresenham's Circle Algorithm
# Parameters:
#   center_x, center_y -> center of the circle
#   radius -> radius of the circle
# Returns:
#   List of (x, y) points representing the circle
# =========================================================
def bresenham_circle(center_x, center_y, radius):

    # Start from the top of the circle
    x = 0
    y = radius

    # Decision parameter
    # Determines whether to move horizontally or diagonally
    d = 3 - 2 * radius

    # List to store all computed points
    points = []

    # -----------------------------------------------------
    # Function: add_symmetric_points
    # Purpose:
    #   Add 8 symmetric points around the center
    #   This uses circle symmetry to reduce computations
    # -----------------------------------------------------
    def add_symmetric_points(cx, cy, x, y):   #(10,10,2,1)
        points.extend([
            (cx + x, cy + y),  # right top   (12, 11)
            (cx - x, cy + y),  # left top     (8, 11)
            (cx + x, cy - y),  # right bottom   (12, 9)
            (cx - x, cy - y),  # left bottom     (8, 9)
            (cx + y, cy + x),  # swapped coordinates    (11, 12)
            (cx - y, cy + x),    #  (9, 12)
            (cx + y, cy - x),    #  (11, 8)
            (cx - y, cy - x)     #  (9, 8)
        ])

    # Add the initial symmetric points
    add_symmetric_points(center_x, center_y, x, y)

    # Loop through one octant of the circle
    while x <= y:
        x += 1

        # If the point is inside the circle
        if d < 0:
            d = d + 4 * x + 6
        else:
            # Move diagonally
            y -= 1
            d = d + 4 * (x - y) + 10

        # Add symmetric points
        add_symmetric_points(center_x, center_y, x, y)

    return points


# =========================================================
# Main Program
# Purpose:
#   Initialize pygame and draw the circle on the screen
# =========================================================
if __name__ == "__main__":

    # Define colors
    WHITE = (255, 255, 255)
    BLACK = (0, 0, 0)

    # Screen settings
    WIDTH, HEIGHT = 800, 600
    PIXEL_SIZE = 1  # size of each pixel

    # Circle parameters
    center = (WIDTH // 2, HEIGHT // 2)
    radius = 200

    # Initialize pygame
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Bresenham Circle Algorithm")

    # Fill background
    screen.fill(WHITE)

    # Get circle points
    points = bresenham_circle(center[0], center[1], radius)

    # Draw each point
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

    # Quit pygame
    pygame.quit()