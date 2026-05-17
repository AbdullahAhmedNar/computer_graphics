# Q16: Write a Python program using the Pillow (PIL) library to create a blank RGB image, display it, and save it to a file.

#solution
from PIL import Image  # Import the Image class from Pillow library

# Create a new RGB image
width, height = 600, 400  # Define image width and height
image = Image.new("RGB", (width, height), "white")  # Create a white image 

image.show()  # Display the image on the screen
image.save("blank_image.png")  # Save the image to a file