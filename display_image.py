#Q3: Using Pygame, create a window and display an image with a resized scale inside the screen.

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
#insure the image in the same folder
image = pygame.image.load(r"/Users/manar/Documents/MET/Computer-graphic/cat.jpeg")
#to minimizing the size of image 
image = pygame.transform.scale(image , (500,400))
running= True
while running:
    # if any event happen during running the program
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running =False
        if event.type == pygame.KEYDOWN:
            print("you press a key !")
    screen.fill((255,255,255))
    screen.blit(image ,(100 , 100))
    
    pygame.display.flip()
    
pygame.quit()