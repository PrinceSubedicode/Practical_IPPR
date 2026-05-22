import numpy 
import matplotlib.pyplot as plt
import cv2

image_path = "prince.jpeg"

bgr_image = cv2.imread(image_path)
rgb_image = cv2.cvtColor(bgr_image, cv2.COLOR_BGR2RGB)
grayscale_image = cv2.cvtColor(bgr_image, cv2.COLOR_BGR2GRAY)
_,binary_image = cv2.threshold(grayscale_image, 127, 255, cv2.THRESH_BINARY)

plt.figure(figsize=(10, 4))

plt.subplot(1, 4, 1)
plt.title("bgr image")
plt.imshow(bgr_image)

plt.subplot(1, 4, 2)
plt.title("RGB image")
plt.imshow(rgb_image)

plt.subplot(1, 4, 3)
plt.title("grayscale image")
plt.imshow(grayscale_image, cmap="gray")

plt.subplot(1, 4, 4)
plt.title("binary image")
plt.imshow(binary_image, cmap="gray")

plt.show()
