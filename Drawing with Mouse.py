#Q4: Write a Pygame program that allows the user to draw freely on the screen using the mouse with color-changing options via keyboard input and screen clearing functionality.**


#solution
# Drawing with Mouse 
#    انشاء نافذه ورسم بعض الاشكال  
import pygame 
import pygame.font as f
# Initialize Pygame 
pygame.init() 

# Set window dimensions 
WIDTH, HEIGHT = 800, 600 
screen = pygame.display.set_mode((WIDTH, HEIGHT)) 
text="C: Clear, B: Black, R:Red, G:Green , Esc:Exit. " 

# Set window title 
pygame.display.set_caption("Draw with Mouse") 
font = f.Font(None, 36) # Default font, size 36 

# Define colors (RGB format) 
WHITE = (255, 255, 255) 
BLACK = (0,0 ,0 ) 
RED = (255,0 ,0 ) 
GREEN = (0,255,0 ) 

# Variables for drawing 

#pressed of mouse
drawing = False  
# Stores the last mouse position
#لتخزين اخر نقطة رسم
#نرسم خط متصل بين نقطتين 
#مفيش اى مكان متخزن
last_pos = None 
# Default drawing color   
line_color = BLACK 
# Thickness of the drawing line
line_width = 5   
# Thickness of the drawing line 

# Main loop 
screen.fill(WHITE)  # White background 

running = True 
while running: 
    # Handle events 
    for event in pygame.event.get(): 
        # Quit event 
        if event.type == pygame.QUIT: 
            running = False 

        # Mouse button down event 
        if event.type == pygame.MOUSEBUTTONDOWN: 
            if event.button == 1: # Left mouse button 
                drawing = True 
                # الموضع الحالى للماوس كبدايه للخط
                last_pos = event.pos   # Start drawing from this position 

        # Mouse button up event 
        if event.type == pygame.MOUSEBUTTONUP: 
            if event.button == 1: # Left mouse button 
                drawing = False 
                last_pos = None # Stop drawing 

        # Mouse motion event 
        if event.type == pygame.MOUSEMOTION: 
            if drawing:  # If the mouse button is pressed 
                current_pos = event.pos 
                if last_pos is not None: 
                    # Draw a line from the last position to the current position 
                    pygame.draw.line(screen, line_color, last_pos, 
current_pos, line_width) 
                    last_pos = current_pos # Update the last position 

        # Key press event (clear screen) 
        if event.type == pygame.KEYDOWN: 
            if event.key == pygame.K_c:  # Press 'C' to clear the screen 
                screen.fill(WHITE) 
            if event.key == pygame.K_b:  # Press 'B' to Black 
                line_color = BLACK 
            if event.key == pygame.K_r:  # Press 'R' to Red 
                line_color = RED 
            if event.key == pygame.K_g:  # Press 'G' to clear the screen 
                line_color = GREEN 
            if event.key == pygame.K_ESCAPE:  # Exit if Escape key is pressed 
                running = False 
                                    #antialias
        text_surface = font.render(text,False, BLACK) 
        #copy
        screen.blit(text_surface, (10, 10))  # Display text at (10, 10) 
        # Update the display 
        pygame.display.flip() 

# Quit Pygame 
pygame.quit()