import os
import cv2

os.environ['MPLCONFIGDIR'] = r'C:\Users\LENOVO\.gemini\antigravity\brain\b768dafa-3595-483f-97f3-a6502a8b1ef6\scratch'
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

repo_dir = r'C:\Users\LENOVO\.gemini\antigravity\scratch\erosion-and-dilation'
assets_dir = os.path.join(repo_dir, 'assets')
os.makedirs(assets_dir, exist_ok=True)

src_img = r'C:\Users\LENOVO\.gemini\antigravity\brain\b768dafa-3595-483f-97f3-a6502a8b1ef6\.user_uploaded\media_1796181061963_2e10de58.jpg'
dest_img = os.path.join(repo_dir, 'image.png')

img = cv2.imread(src_img)
print('Image shape:', img.shape)
cv2.imwrite(dest_img, img)
cv2.imwrite(os.path.join(assets_dir, 'image.png'), img)

h, w = img.shape[:2]
aspect = w / h
fig_h = 7
fig_w = fig_h * aspect

# 1. Original Image
fig, ax = plt.subplots(figsize=(fig_w, fig_h))
ax.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
ax.set_title("Original Image")
ax.axis("off")
plt.tight_layout()
plt.savefig(os.path.join(assets_dir, 'output_1_original.png'), bbox_inches='tight', dpi=150)
plt.close()

# 2. Erosion
kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (5, 5))
erosion = cv2.erode(img, kernel, iterations=1)

fig, ax = plt.subplots(figsize=(fig_w, fig_h))
ax.imshow(cv2.cvtColor(erosion, cv2.COLOR_BGR2RGB))
ax.set_title("Image Erosion")
ax.axis("off")
plt.tight_layout()
plt.savefig(os.path.join(assets_dir, 'output_2_erosion.png'), bbox_inches='tight', dpi=150)
plt.close()

# 3. Dilation
dilation = cv2.dilate(img, kernel, iterations=1)

fig, ax = plt.subplots(figsize=(fig_w, fig_h))
ax.imshow(cv2.cvtColor(dilation, cv2.COLOR_BGR2RGB))
ax.set_title("Image Dilation")
ax.axis("off")
plt.tight_layout()
plt.savefig(os.path.join(assets_dir, 'output_3_dilation.png'), bbox_inches='tight', dpi=150)
plt.close()

print("All erosion and dilation outputs generated successfully!")
