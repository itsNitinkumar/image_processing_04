import numpy as np
import matplotlib.pyplot as plt

N = 8
basis_display = np.zeros((64, 64))

for u in range(N):
    for v in range(N):
        basis = np.zeros((N, N))
        for x in range(N):
            for y in range(N):
                basis[x, y] = np.cos(2 * np.pi * (u * x / N + v * y / N))
        
        row_start = u * 8
        col_start = v * 8
        basis_display[row_start:row_start+8, col_start:col_start+8] = basis

basis_display = (basis_display - basis_display.min()) / (basis_display.max() - basis_display.min())

plt.figure(figsize=(8, 8))
plt.imshow(basis_display, cmap='gray')
plt.title("Step 1: 8×8 2-D DFT Basis Functions (displayed as 64×64)")
plt.axis('off')
plt.tight_layout()
plt.savefig("step1_dft_basis.png", dpi=150, bbox_inches='tight')
plt.show()
