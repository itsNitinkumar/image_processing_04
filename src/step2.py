import numpy as np
import matplotlib.pyplot as plt

img_size = 64
image = np.zeros((img_size, img_size))

x0 = int(input("Enter top-left x position: "))
y0 = int(input("Enter top-left y position: "))
w  = int(input("Enter width of rectangle: "))
h  = int(input("Enter height of rectangle: "))

image[y0:y0+h, x0:x0+w] = 1

plt.figure(figsize=(6, 6))
plt.imshow(image, cmap='gray')
plt.title(f"Step 2: Binary Rectangle Image ({w}×{h} at ({x0},{y0}))")
plt.axis('off')
plt.tight_layout()
plt.savefig("step2_rectangle.png", dpi=150, bbox_inches='tight')
plt.show()

np.save("rectangle.npy", image)
