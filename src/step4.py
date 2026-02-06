import numpy as np
import matplotlib.pyplot as plt

def dft2d(img):
    M, N = img.shape
    DFT = np.zeros((M, N), dtype=complex)

    for u in range(M):
        for v in range(N):
            s = 0
            for x in range(M):
                for y in range(N):
                    s += img[x, y] * np.exp(
                        -2j * np.pi * ((u * x) / M + (v * y) / N)
                    )
            DFT[u, v] = s
    return DFT

image = np.load("rectangle.npy")
M, N = image.shape

centered = np.zeros_like(image)
for x in range(M):
    for y in range(N):
        centered[x, y] = image[x, y] * ((-1) ** (x + y))

plt.figure(figsize=(6, 6))
plt.imshow(centered, cmap='gray')
plt.title("Step 4a: Centered Image f(x,y)·(-1)^(x+y)")
plt.axis('off')
plt.tight_layout()
plt.savefig("step4a_centered_image.png", dpi=150, bbox_inches='tight')
plt.show()

dft_centered = dft2d(centered)
magnitude = np.log(1 + np.abs(dft_centered))

plt.figure(figsize=(6, 6))
plt.imshow(magnitude, cmap='gray')
plt.title("Step 4b: 2-D DFT Magnitude of Centered Image")
plt.colorbar(label='Log Magnitude')
plt.tight_layout()
plt.savefig("step4b_centered_dft_magnitude.png", dpi=150, bbox_inches='tight')
plt.show()
