# Q14: Write a Pygame program to draw a circle using the parametric circle equation.

#solution
import pygame
import math


# Initialize pygame
pygame.init()


# Create a window with size 600 x 500 pixels
# Store it in the variable screen
screen = pygame.display.set_mode((600, 500))


# Set window title
pygame.display.set_caption("Parametric Circle Drawing Algorithm")


# Define colors using RGB system
WHITE = (255, 255, 255)   # White color
BLACK = (0, 0, 0)        # Black color


# Fill the screen background with white color
screen.fill(WHITE)


# Define the center of the circle
center_x, center_y = 300, 250


# Define the radius of the circle
radius = 200


# Loop through angles from 0 to 359 degrees
for theta in range(0, 360):

    # Convert angle from degrees to radians
    rad = math.radians(theta)      # 90 => pi / 2  , 180 => pi 

    # Calculate x coordinate using parametric equation
    x = center_x + radius * math.cos(rad)

    # Calculate y coordinate using parametric equation
    # Negative sign because screen y-axis increases downward
    y = center_y - radius * math.sin(rad)

    # Draw a very small circle (point) at each coordinate
    # Repeating points forms a complete circle
    pygame.draw.circle(
        screen,
        BLACK,
        (round(x), round(y)),
        1
    )


# Update the display to show the drawing
pygame.display.flip()


# Variable to keep program running
running = True


# Main loop until user closes the window
while running:

    # Get all events like keyboard or window close
    for event in pygame.event.get():

        # If window is closed
        # Or ESC key is pressed
        if event.type == pygame.QUIT or \
           (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):

            # Stop loop and exit program
            running = False


# Quit pygame and close the program
pygame.quit()