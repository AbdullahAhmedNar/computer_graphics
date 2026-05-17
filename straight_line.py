#Q8: Write a Pygame program to draw a line between two points using the line equation method.


#solution
# Function to draw a line using the line equation (y = mx + c)
def draw_line_equation(x0, y0, x1, y1):
    # Calculate slope (m) and y-intercept (c)
    if x0 == x1:  # Vertical line (infinite slope)
        for y in range(min(y0, y1), max(y0, y1) + 1):
            screen.set_at((x0,y), Red)
        return

    m = (y1 - y0) / (x1 - x0)  # Slope
    c = y0 - m * x0  # Y-intercept

    # Draw the line
    if abs(x1 - x0) > abs(y1 - y0):  # Shallow line (more horizontal)
        for x in range(min(x0, x1), max(x0, x1) + 1):
            y = m * x + c
            screen.set_at((x,round(y)), Black)
    else:  # Steep line (more vertical)
        for y in range(min(y0, y1), max(y0, y1) + 1):
            x = (y - c) / m
            screen.set_at((round(x),y), Blue)


import pygame
pygame.init()


if __name__ == "__main__":
    # Define colors
    Black = (0, 0, 0)
    Red = (255, 0, 0)
    Blue = (0, 0, 255)
    White = (255, 255, 255)

    # 50,50,700,500
    x0, y0, x1, y1 = map(int, input("Enter x0, y0, x1, y1: ").split(','))

    # Set up display
    screen = pygame.display.set_mode((800, 600))
    pygame.display.set_caption("Line Drawing Using Line Equation")
    screen.fill(White)


    # Draw the line
    draw_line_equation(x0, y0, x1, y1)

    # Add text labels
    font = pygame.font.Font("freesansbold.ttf", 13)
    text_surface = font.render(f"({x0},{y0})", True, Black)  #(f-string, Anti-aliasing, text_color)
    screen.blit(text_surface, (x0, y0 - 17))
    text_surface = font.render(f"({x1},{y1})", True, Black)
    screen.blit(text_surface, (x1, y1 + 3))

    # Update the display
    pygame.display.flip()

    # Main loop
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False

    pygame.quit()