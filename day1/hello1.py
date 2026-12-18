from PIL import Image

img = Image.open("1/image.png")
img = img.resize((300, 400))
img.show()

