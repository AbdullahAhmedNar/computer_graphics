# Q19: Write a Python program using Pillow (PIL) to generate a grayscale gradient image by manually setting pixel values.**

#solution
from PIL import Image  # Import Image class

width, height = 300, 100  # Define image size
image = Image.new("RGB", (width, height))  # Create blank RGB image

# Loop through each pixel position
for x in range(width):  # Iterate over image width
    for y in range(height):  # Iterate over image height
        value = int((x / width) * 255)  # Calculate grayscale value
        image.putpixel((x, y), (value, value, value))  # Set pixel color

image.show()  # Display the image