import cv2
import numpy as np

def complement(img):
    # แปลงเป็น float เพื่อความปลอดภัยในการคำนวณ
    img = img.astype(np.float32)

    # คอมพลีเมนต์ (ภาพลบ)
    comp = 255 - img

    # ตัดค่าให้อยู่ในช่วง 0–255 แล้วแปลงกลับเป็น uint8
    return np.clip(comp, 0, 255).astype(np.uint8)

# โหลดภาพ
img = cv2.imread("pic/but.jpg")

# ตรวจสอบว่าโหลดภาพสำเร็จไหม
if img is None:
    print("ไม่พบไฟล์ภาพ")
    exit()

# สร้างภาพคอมพลีเมนต์
output = complement(img)

# แสดงผล
cv2.imshow("Original Image", img)
cv2.imshow("Complement Image", output)

cv2.waitKey(0)
cv2.destroyAllWindows()
