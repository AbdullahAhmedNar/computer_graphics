#Q2: Write a Python program using the Pygame library to draw a red rectangle, a blue circle, and a green line at different positions on the screen

#solution
import pygame
#initialize pygame 
pygame.init()
# create window using pygame.display.set_mode((width,hight))
screen=pygame.display.set_mode((800,600))
#set a title of pygame window
pygame.display.set_caption("My First Drawing pygame window")
# fill the entire screen with a solid color (white)
screen.fill((255,255,255))
white= (255,255,255)
red= (255,0,0)
green=(0,255,0)
blue=(0,0,255)
#draw a rectangle shap in the screen and fill color red with (start_x , start_y , width , hight)
# the start origin (0,0) from Top-Left 
pygame.draw.rect(screen,red,(50,50,200,100))
# the circle centered at (100,230) with a radius of 50
pygame.draw.circle(screen,blue,(100,230) ,50) 
#draw line with (start_x , start_y) , (end_x , end_y) , thickness of 6
pygame.draw.line(screen,green,(50,300),(250,300),6) 
# update entire screen to show the drawn graph
# pygame uses a double-buffering technique , drawing occur in the hidden buffer then the flip() swaps it to the visible display
pygame.display.flip()
pygame.time.wait(60000) # execution waiting 60000 millisecond to quit
pygame.quit()