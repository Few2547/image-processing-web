import cv2
import numpy as np

def nothing(x):
    pass

def complement(img, alpha):
    img = img.astype(np.float32)
    comp = 255 - img
    result = (1 - alpha) * img + alpha * comp
    return np.clip(result, 0, 255).astype(np.uint8)

# โหลดภาพ
img = cv2.imread("pic/but.jpg")


cv2.namedWindow("Complement Adjust")

# สร้าง slider
cv2.createTrackbar(
    "Strength",        # ชื่อ slider
    "Complement Adjust",
    0,                 # ค่าเริ่มต้น
    100,               # ค่าสูงสุด
    nothing
)

while True:
    strength = cv2.getTrackbarPos("Strength", "Complement Adjust")
    alpha = strength / 100.0

    output = complement(img, alpha)

    cv2.imshow("Complement Adjust", output)

    if cv2.waitKey(1) & 0xFF == 27:  # กด ESC ออก
        break

cv2.destroyAllWindows()
