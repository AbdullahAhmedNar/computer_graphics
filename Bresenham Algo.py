#Q11: Write a Pygame program to draw a line using Bresenham’s line drawing algorithm.

#solution
import pygame

# =========================================
# Function: draw_line_bresenham
# Purpose:
#   Compute all pixel points between two coordinates
#   using Bresenham's line algorithm
# Returns:
#   A list of (x, y) pixels representing the line
# =========================================
def draw_line_bresenham(x0, y0, x1, y1):
    dx = abs(x1 - x0)
    dy = abs(y1 - y0)
    steep = dy > dx

    # If the line is steep, swap x and y
    if steep:
        x0, y0 = y0, x0
        x1, y1 = y1, x1
        dx, dy = dy, dx

    # Ensure we move from left to right
    if x0 > x1:
        x0, x1 = x1, x0
        y0, y1 = y1, y0

    dx = x1 - x0
    dy = abs(y1 - y0)

    # Determine direction of y movement
    y_step = 1 if y0 < y1 else -1

    # Decision variable
    p = 2 * dy - dx
    y = y0

    pixels = []

    # Move along x
    for x in range(x0, x1 + 1):

        # Store the pixel
        if steep:
            pixels.append((y, x))
        else:
            pixels.append((x, y))

        # Decide whether to move in y
        if p >= 0:
            y += y_step
            p -= 2 * dx

        p += 2 * dy

    return pixels


# =========================================
# Function: draw_grid
# Purpose:
#   Draw a grid on the screen where each cell
#   represents a scaled pixel
# =========================================
def draw_grid(surface, width, height, PIXEL_SIZE, grid_color):

    # Draw vertical lines
    for x in range(0, width * PIXEL_SIZE, PIXEL_SIZE):
        pygame.draw.line(surface, grid_color, (x, 0), (x, height * PIXEL_SIZE))

    # Draw horizontal lines
    for y in range(0, height * PIXEL_SIZE, PIXEL_SIZE):
        pygame.draw.line(surface, grid_color, (0, y), (width * PIXEL_SIZE, y))


# =========================================
# Main program
# Purpose:
#   Initialize pygame, draw grid and line
#   using Bresenham algorithm, and display it
# =========================================
if __name__ == "__main__":
    pygame.init()

    # Grid size
    res_w, res_h = 50, 30
    PIXEL_SIZE = 15

    # Create window
    screen = pygame.display.set_mode((res_w * PIXEL_SIZE, res_h * PIXEL_SIZE))
    pygame.display.set_caption("Bresenham's Algorithm")

    # Colors
    background_color = (255, 255, 255)
    line_color = (255, 0, 0)
    grid_color = (200, 200, 200)

    # Clear screen and draw grid
    screen.fill(background_color)
    draw_grid(screen, res_w, res_h, PIXEL_SIZE, grid_color)

    # Start and end points
    line_start = (2, 2)
    line_end = (35, 25)

    # Compute line pixels
    pixels = draw_line_bresenham(*line_start, *line_end)

    print("Generated pixels:", pixels)

    # Draw pixels as squares
    for x, y in pixels:
        pygame.draw.rect(
            screen,
            line_color,
            (x * PIXEL_SIZE, y * PIXEL_SIZE, PIXEL_SIZE, PIXEL_SIZE)
        )

    # Draw ideal line for comparison
    pygame.draw.line(
        screen,
        (0, 0, 0),
        (line_start[0] * PIXEL_SIZE + PIXEL_SIZE // 2,
         line_start[1] * PIXEL_SIZE + PIXEL_SIZE // 2),
        (line_end[0] * PIXEL_SIZE + PIXEL_SIZE // 2,
         line_end[1] * PIXEL_SIZE + PIXEL_SIZE // 2),
        2
    )

    pygame.display.flip()

    # Main loop
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                running = False

    pygame.quit()