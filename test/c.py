import cv2
import numpy as np

# ======================
# Complement Function
# ======================
def complement(img):
    img = img.astype(np.float32)
    comp = 255 - img
    return np.clip(comp, 0, 255).astype(np.uint8)

# ======================
# Load Image
# ======================
img = cv2.imread("pic/but.jpg")

if img is None:
    print("ไม่พบไฟล์ภาพ")
    exit()

comp_img = complement(img)

# ======================
# Buttons
# ======================
buttons = {
    "Original":   (10, 10, 140, 50),
    "Complement": (160, 10, 180, 50),
    "Compare":    (350, 10, 140, 50)
}

mode = "Compare"

def mouse_click(event, x, y, flags, param):
    global mode
    if event == cv2.EVENT_LBUTTONDOWN:
        for name, (bx, by, bw, bh) in buttons.items():
            if bx <= x <= bx + bw and by <= y <= by + bh:
                mode = name

cv2.namedWindow("Image Compare")
cv2.setMouseCallback("Image Compare", mouse_click)

# ======================
# Main Loop
# ======================
while True:

    if mode == "Original":
        display = img.copy()

    elif mode == "Complement":
        display = comp_img.copy()

    else:  # Compare
        display = np.hstack((img, comp_img))

    # วาดปุ่ม
    for name, (x, y, w, h) in buttons.items():
        color = (0,255,0) if name == mode else (200,200,200)
        cv2.rectangle(display, (x,y), (x+w,y+h), color, -1)
        cv2.putText(display, name, (x+10,y+32),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0,0,0), 2)

    cv2.imshow("Image Compare", display)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cv2.destroyAllWindows()
