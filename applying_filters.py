# Q15: Write a Python program using PIL to apply a blur filter to an image and save the result.

#solution
from PIL import Image, ImageFilter  # Import Image and filter tools

# Open an existing image
image = Image.open("rabbit.jpg")  # Load image from file

# Apply blur filter
blurred = image.filter(ImageFilter.BLUR)  # Create blurred version

blurred.save("blurred_rabbit.jpg")  # Save blurred image
blurred.show()  # Display blurred image