import cv2
import matplotlib.pyplot as plt

# อ่านภาพ
img = cv2.imread("pic/rgb1.jpg")
img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

# =========================
# 1) Equalization แบบ RGB 
# =========================
b, g, r = cv2.split(img)

r_eq = cv2.equalizeHist(r)
g_eq = cv2.equalizeHist(g)
b_eq = cv2.equalizeHist(b)

img_rgb_eq = cv2.merge((b_eq, g_eq, r_eq))
img_rgb_eq_rgb = cv2.cvtColor(img_rgb_eq, cv2.COLOR_BGR2RGB)

# =========================
# 2) Equalization แบบ YCrCb (แนะนำ)
# =========================
ycrcb = cv2.cvtColor(img, cv2.COLOR_BGR2YCrCb)
y, cr, cb = cv2.split(ycrcb)

y_eq = cv2.equalizeHist(y)

img_y_eq = cv2.cvtColor(cv2.merge((y_eq, cr, cb)),
                        cv2.COLOR_YCrCb2BGR)
img_y_eq_rgb = cv2.cvtColor(img_y_eq, cv2.COLOR_BGR2RGB)

# =========================
# แสดงผล
# =========================
plt.figure(figsize=(12,6))

plt.subplot(1,3,1)
plt.title("Original")
plt.imshow(img_rgb)
plt.axis("off")

plt.subplot(1,3,2)
plt.title("Equalization (RGB)")
plt.imshow(img_rgb_eq_rgb)
plt.axis("off")

plt.subplot(1,3,3)
plt.title("Equalization (Y - YCrCb)")
plt.imshow(img_y_eq_rgb)
plt.axis("off")

plt.tight_layout()
plt.show()
