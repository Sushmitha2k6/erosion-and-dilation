# Implementation of Erosion and Dilation Using OpenCV

## Aim

To write a Python program using OpenCV to perform morphological operations such as Erosion and Dilation on an image.

The program performs the following operations:

- Image Erosion
- Image Dilation

---

## Software Used

- Anaconda – Python 3.7 / Python 3.x
- Jupyter Notebook / VS Code
- OpenCV (`cv2`)
- NumPy
- Matplotlib

---

## Algorithm

### Step 1:
Import the required libraries: OpenCV, NumPy, and Matplotlib.

### Step 2:
Load the input image using `cv2.imread()`.

### Step 3:
Display the original image.

### Step 4:
Create a structuring element (kernel) of suitable size using `cv2.getStructuringElement()`.

### Step 5: Image Erosion
- Apply the erosion operation using `cv2.erode()` with the created kernel.
- Remove pixels from the boundaries of foreground objects (bright regions shrink, dark regions expand).
- Display the eroded image.

### Step 6: Image Dilation
- Apply the dilation operation using `cv2.dilate()` with the same kernel.
- Add pixels to the boundaries of foreground objects (bright regions expand, dark gaps shrink).
- Display the dilated image.

### Step 7:
Compare the original, eroded, and dilated images.

---

## Developed By

- **Name:** SUSHMITHA S
- **Register No:** 212224230282

---

## Program & Output

### 1. Original Image
```python
import cv2
import matplotlib.pyplot as plt

img = cv2.imread("image.png")
plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
plt.title("Original Image")
plt.axis("off")
plt.show()
```

<img width="420" alt="Original Image" src="assets/output_1_original.png" />

---

### 2. Erosion
```python
kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (5, 5))
erosion = cv2.erode(img, kernel, iterations=1)

plt.imshow(cv2.cvtColor(erosion, cv2.COLOR_BGR2RGB))
plt.title("Image Erosion")
plt.axis("off")
plt.show()
```

<img width="420" alt="Image Erosion" src="assets/output_2_erosion.png" />

---

### 3. Dilation
```python
kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (5, 5))
dilation = cv2.dilate(img, kernel, iterations=1)

plt.imshow(cv2.cvtColor(dilation, cv2.COLOR_BGR2RGB))
plt.title("Image Dilation")
plt.axis("off")
plt.show()
```

<img width="420" alt="Image Dilation" src="assets/output_3_dilation.png" />

---

## Result

Thus, the morphological operations **Erosion** and **Dilation** are successfully implemented using OpenCV.
