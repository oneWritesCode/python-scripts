from PIL import Image

Image.MAX_IMAGE_PIXELS = None  # disables the safety cap entirely
img = Image.open("input.png")
img.thumbnail((1280, 1280))
img.save("output.png", optimize=True)