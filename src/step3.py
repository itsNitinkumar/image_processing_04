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

dft_img = dft2d(image)
magnitude = np.log(1 + np.abs(dft_img))

plt.figure(figsize=(6, 6))
plt.imshow(magnitude, cmap='gray')
plt.title("Step 3: 2-D DFT Magnitude Spectrum")
plt.colorbar(label='Log Magnitude')
plt.tight_layout()
plt.savefig("step3_dft_magnitude.png", dpi=150, bbox_inches='tight')
plt.show()
