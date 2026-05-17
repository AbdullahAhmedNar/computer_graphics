# Q1: Write a Python program using the Pygame library to create a game window with a black background and display the title "MY FIRST PYGAME WINDOW".

# solution
import pygame
pygame.init()

width = 600
hight = 500
screen = pygame.display.set_mode((width,hight))
pygame.display.set_caption("MY FIRST PYGAME WINDOW")

#Define colors
WHITE = (255,255,255)
BLACK = (0,0,0)

running= True
while running:
    # if any event happen during running the program
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running =False
            
    screen.fill(BLACK)
    pygame.display.flip()
pygame.quit()