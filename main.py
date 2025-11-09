import cv2
import numpy as np
import matplotlib.pyplot as plt
image_rgb=cv2.cvtColor(cv2.imread('2025-11-09.png'),cv2.COLOR_BGR2RGB)
image_gray=cv2.cvtColor(cv2.imread('2025-11-09.png'),cv2.COLOR_BGR2GRAY)
brightness_matrix=np.ones(image_rgb.shape,dtype='uint8')*50
brighter_rgb=cv2.add(image_rgb,brightness_matrix)
plt.figure(figsize=(15, 15 ))
plt.subplot(1,3,1)
plt.imshow(image_gray, cmap='gray')
plt.title("Grayscale Image")
plt.axis('off')
plt.subplot(1,3,2)
plt.imshow(brighter_rgb)
plt.title("Brighter RGB Image")
plt.axis('off')
plt.subplot(1,3,3)
plt.imshow(image_rgb)
plt.title("Original Image")
plt.axis('off')
plt.tight_layout()
plt.show()