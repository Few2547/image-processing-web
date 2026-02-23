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

def canny_edge(gray, noise):
    if noise < 100:
        t1, t2 = 50, 120
    elif noise < 300:
        t1, t2 = 80, 160
    else:
        t1, t2 = 120, 200
    return cv2.Canny(gray, t1, t2)

# ---------- Combine Edge ----------
def edge_detection_all(gray, ksize, noise):
    p = prewitt_edge(gray)
    s = sobel_edge(gray, ksize)
    c = canny_edge(gray, noise)

    _, p = cv2.threshold(p, 50, 255, cv2.THRESH_BINARY)
    _, s = cv2.threshold(s, 50, 255, cv2.THRESH_BINARY)

    combined = cv2.bitwise_or(p, s)
    combined = cv2.bitwise_or(combined, c)

    return combined

# ---------- Overlay ----------
def overlay_edges_on_image(color_img, edge_map, edge_color=(255, 255, 0)):
    overlay = color_img.copy()
    mask = edge_map > 0
    overlay[mask] = edge_color
    return overlay

# ---------- Noise ----------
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

# ---------- Buttons ----------
buttons = {
    "Original":      (10, 10, 140, 50),
    "Prewitt":       (160, 10, 140, 50),
    "Sobel":         (310, 10, 140, 50),
    "Canny":         (460, 10, 140, 50),
    "OverlayAll":    (610, 10, 180, 50)
}

mode = "Original"

def mouse_click(event, x, y, flags, param):
    global mode
    if event == cv2.EVENT_LBUTTONDOWN:
        for name, (bx, by, bw, bh) in buttons.items():
            if bx <= x <= bx + bw and by <= y <= by + bh:
                mode = name

# ---------- Main ----------
img = cv2.imread("pic/scan1.jpg")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

cv2.namedWindow("Edge Detection")
cv2.setMouseCallback("Edge Detection", mouse_click)

while True:
    noise = estimate_noise(gray)
    k = select_kernel_by_noise(noise)

    proc = gray.copy()
    if noise > 300:
        proc = cv2.GaussianBlur(proc, (5,5), 0)

    # ===== MODE SWITCH =====
    if mode == "Original":
        display = img.copy()

    elif mode == "Prewitt":
        edges = prewitt_edge(proc)
        display = cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)

    elif mode == "Sobel":
        edges = sobel_edge(proc, k)
        display = cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)

    elif mode == "Canny":
        edges = canny_edge(proc, noise)
        display = cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)

    elif mode == "OverlayAll":
        combined_edges = edge_detection_all(proc, k, noise)
        display = overlay_edges_on_image(img, combined_edges)

    # ---------- Draw Buttons ----------
    for name, (x, y, w, h) in buttons.items():
        color = (0,255,0) if name == mode else (200,200,200)
        cv2.rectangle(display, (x,y), (x+w,y+h), color, -1)
        cv2.putText(display, name, (x+10,y+32),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0,0,0), 2)

    cv2.imshow("Edge Detection", display)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cv2.destroyAllWindows()
