
from PIL import Image
import numpy as np

img = Image.open("sample.jpg")


img_array = np.array(img)

print("Shape of image:", img_array.shape)

# Print pixel values (first 5x5 area)
print("\nPixel values:\n", img_array[:5, :5])


if len(img_array.shape) == 3:
    print("\nChannels:", img_array.shape[2])
else:
    print("\nChannels: 1 (Grayscale)")