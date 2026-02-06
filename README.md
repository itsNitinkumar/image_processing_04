# Image Processing Lab 4: 2-D Discrete Fourier Transform (DFT)

This lab implements a complete 2-D DFT analysis system without using any ready-made DFT/FFT functions.

## Lab Objectives

1. **Step 1**: Generate the basis of an 8×8 2-D DFT and display it as a 64×64 image
2. **Step 2**: Create a binary 64×64 image containing a rectangle with user-specified parameters
3. **Step 3**: Compute and plot the 2-D DFT for the rectangle image
4. **Step 4**: Compute and plot the 2-D DFT for the centered image (multiplied by (-1)^(x+y))

## Requirements

- Python 3.7+
- NumPy
- Matplotlib

Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Run All Steps Sequentially

```bash
# use script
./run.sh

# or use .py file directly 
python scr/step1.py
python scr/step2.py
python scr/step3.py
python scr/step4.py
```

### Step 2 Input Parameters

When running step 2, you'll be prompted to enter:
- **Top-left x position**: X-coordinate of rectangle's top-left corner (0-63)
- **Top-left y position**: Y-coordinate of rectangle's top-left corner (0-63)
- **Width**: Width of the rectangle in pixels
- **Height**: Height of the rectangle in pixels

Example inputs:
```
Enter top-left x position: 20
Enter top-left y position: 15
Enter width of rectangle: 25
Enter height of rectangle: 30
```

## Implementation Details

### DFT Formula

The 2-D DFT is computed using the formula:

```
F(u,v) = Σ Σ f(x,y) · e^(-2πj(ux/M + vy/N))
         x y
```

where:
- `f(x,y)` is the input image
- `F(u,v)` is the DFT coefficient
- `M, N` are image dimensions
- `u, v` are frequency coordinates

### Centering Transform

Step 4 applies the centering transform:

```
g(x,y) = f(x,y) · (-1)^(x+y)
```

This multiplies the image by a checkerboard pattern, which shifts the zero-frequency component to the center of the spectrum.

## Output Files

After running all steps, the following images will be generated:

- `step1_dft_basis.png` - 8×8 DFT basis functions displayed as 64×64 image
- `step2_rectangle.png` - Binary rectangle image
- `step3_dft_magnitude.png` - 2-D DFT magnitude spectrum
- `step4a_centered_image.png` - Centered rectangle image
- `step4b_centered_dft_magnitude.png` - DFT magnitude of centered image
- `rectangle.npy` - Saved rectangle array for steps 3 and 4