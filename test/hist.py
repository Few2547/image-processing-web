import cv2
import matplotlib.pyplot as plt

# =========================
# อ่านภาพ
# =========================
img = cv2.imread("pic/rgb1.jpg")
img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

# =========================
# 1) Histogram Equalization (Color - YCrCb)
# =========================
ycrcb = cv2.cvtColor(img, cv2.COLOR_BGR2YCrCb)
y, cr, cb = cv2.split(ycrcb)

y_eq = cv2.equalizeHist(y)
img_color_eq = cv2.cvtColor(
    cv2.merge((y_eq, cr, cb)),
    cv2.COLOR_YCrCb2BGR
)
img_color_eq_rgb = cv2.cvtColor(img_color_eq, cv2.COLOR_BGR2RGB)

# =========================
# 2) Grayscale + Histogram Equalization
# =========================
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
gray_eq = cv2.equalizeHist(gray)

# =========================
# แสดงภาพ
# =========================
plt.figure(figsize=(12,8))

plt.subplot(2,1,1)
plt.title("Original Color Image")
plt.imshow(img_rgb)
plt.axis('off')

plt.subplot(2,1,2)
plt.title("Color Image (Histogram Equalization)")
plt.imshow(img_color_eq_rgb)
plt.axis('off')

#plt.subplot(2,2,3)
#plt.title("Grayscale Image")
#plt.imshow(gray, cmap='gray')
#plt.axis('off')

#plt.subplot(2,2,4)
#plt.title("Grayscale Image (Histogram Equalization)")
#plt.imshow(gray_eq, cmap='gray')
#plt.axis('off')

plt.tight_layout()
plt.show()

# =========================
# แสดง Histogram
# =========================
def plot_hist(img, title):
    hist = cv2.calcHist([img], [0], None, [256], [0,256])
    plt.plot(hist)
    plt.title(title)
    plt.xlabel("Intensity Value")
    plt.ylabel("Pixel Count")
    plt.xlim([0,256])

plt.figure(figsize=(12,6))

plt.subplot(2,2,1)
plot_hist(gray, "Histogram: Grayscale (Original)")

plt.subplot(2,2,2)
plot_hist(gray_eq, "Histogram: Grayscale (Equalized)")

plt.subplot(2,2,3)
plot_hist(y, "Histogram: Y Channel (Original)")

plt.subplot(2,2,4)
plot_hist(y_eq, "Histogram: Y Channel (Equalized)")

plt.tight_layout()
plt.show()
