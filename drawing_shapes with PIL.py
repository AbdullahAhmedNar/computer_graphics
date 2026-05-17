# Q17: Write a Python program using Pillow (PIL) to draw basic shapes (rectangle, circle, and line) on a blank image and save it.

#solution
from PIL import Image, ImageDraw  # Import Image and drawing tools

# Create a blank white image
image = Image.new("RGB", (600, 400), "white")  # Create image canvas
draw = ImageDraw.Draw(image)  # Create drawing object

# Draw a rectangle
draw.rectangle((50, 50, 250, 150), fill="red")  # Draw red rectangle  (x1, y1, x2, y2)

# Draw a circle (ellipse)
draw.ellipse((300, 100, 400, 200), fill="blue")  # Draw blue circle   ()

# Draw a line
draw.line((50, 300, 550, 300), fill="green", width=5)  # Draw green line  (x1, y1, x2, y2)

image.save("shapes.png")  # Save the image
image.show()  # Display the image