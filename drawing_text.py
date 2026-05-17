# Q18: Write a Python program using Pillow (PIL) to write text on a blank image and save it.

#solution
from PIL import Image, ImageDraw  # Import Image and drawing tools

# Create a blank white image
image = Image.new("RGB", (300, 200), "white")  # Create image canvas
draw = ImageDraw.Draw(image)  # Create drawing object

# Draw text on the image
draw.text((100, 90), "Computer Graphics", fill="black")  # Add black text

image.save("text_image.png")  # Save the image
image.show()  # Display the image