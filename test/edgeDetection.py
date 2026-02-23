import cv2
import numpy as np

# ---------- Edge Functions ----------
def prewitt_edge(gray):
    kx = np.array([[-1, 0, 1],
                   [-1, 0, 1],
                   [-1, 0, 1]])
    ky = np.array([[ 1,  1,  1],
                   [ 0,  0,  0],
                   [-1, -1, -1]])
    gx = cv2.filter2D(gray, cv2.CV_64F, kx)
    gy = cv2.filter2D(gray, cv2.CV_64F, ky)
    mag = cv2.magnitude(gx, gy)
    return cv2.normalize(mag, None, 0, 255, cv2.NORM_MINMAX).astype(np.uint8)

def sobel_edge(gray, ksize):
    gx = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=ksize)
    gy = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=ksize)
    mag = cv2.magnitude(gx, gy)
    return cv2.normalize(mag, None, 0, 255, cv2.NORM_MINMAX).astype(np.uint8)

def laplacian_edge(gray, ksize):
    lap = cv2.Laplacian(gray, cv2.CV_64F, ksize=ksize)
    lap = np.abs(lap)
    return cv2.normalize(lap, None, 0, 255, cv2.NORM_MINMAX).astype(np.uint8)

# ---------- Noise Estimation ----------
def estimate_noise(gray):
    lap = cv2.Laplacian(gray, cv2.CV_64F)
    return lap.var()

def select_kernel_by_noise(noise):
    if noise < 100:
        return 3
    elif noise < 300:
        return 5
    else:
        return 7

# ---------- Button ----------
buttons = {
    "Prewitt":   (10, 10, 140, 50),
    "Sobel":     (160, 10, 140, 50),
    "Laplacian": (310, 10, 160, 50)
}

mode = "Prewitt"

def mouse_click(event, x, y, flags, param):
    global mode
    if event == cv2.EVENT_LBUTTONDOWN:
        for name, (bx, by, bw, bh) in buttons.items():
            if bx <= x <= bx + bw and by <= y <= by + bh:
                mode = name

# ---------- Main ----------
img = cv2.imread("pic/but.jpg")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

cv2.namedWindow("Edge Detection")
cv2.setMouseCallback("Edge Detection", mouse_click)

while True:
    # ประเมิน noise และเลือก kernel อัตโนมัติ
    noise = estimate_noise(gray)
    k = select_kernel_by_noise(noise)

    # blur เพิ่มถ้า noise สูง
    proc = gray.copy()
    if noise > 300:
        proc = cv2.GaussianBlur(proc, (5, 5), 0)

    if mode == "Prewitt":
        edges = prewitt_edge(proc)
    elif mode == "Sobel":
        edges = sobel_edge(proc, k)
    else:
        edges = laplacian_edge(proc, k)

    display = cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)

    # วาดปุ่ม
    for name, (x, y, w, h) in buttons.items():
        color = (0, 255, 0) if name == mode else (200, 200, 200)
        cv2.rectangle(display, (x, y), (x+w, y+h), color, -1)
        cv2.putText(display, name, (x+10, y+32),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 0), 2)

    # แสดงข้อมูล
    cv2.putText(display, f"Mode: {mode}", (10, display.shape[0]-50),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255,255,255), 2)
    cv2.putText(display, f"Noise: {noise:.1f}", (10, display.shape[0]-30),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255,255,255), 2)
    cv2.putText(display, f"Kernel: {k}x{k}", (200, display.shape[0]-30),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255,255,255), 2)

    cv2.imshow("Edge Detection", display)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cv2.destroyAllWindows()
