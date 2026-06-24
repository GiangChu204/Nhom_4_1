# ==========================================================
# File        : danger_zone.py
# Tác giả     : Nhóm 4
# Mô tả       : Tính toán và vẽ vùng nguy hiểm động phía
#               trước xe dựa trên tốc độ hiện tại.
#               Vùng mở rộng khi tốc độ tăng, thu hẹp khi
#               tốc độ giảm, phản ánh khoảng cách hãm xe.
#
# Thuật toán  : Khoảng dừng S = speed_ms * 1.5 (giây phản xạ)
#               Vùng được định nghĩa trong tọa độ bird-eye view,
#               sau đó chiếu ngược về camera view bằng
#               hàm bird_to_camera() (inverse homography).
# ==========================================================

import cv2
import numpy as np

from config import *

from modules.bird_view import bird_to_camera


# ==========================================================
# Hàm         : create_danger_zone
# Mô tả       : Tính tọa độ đa giác vùng nguy hiểm trong
#               camera view dựa trên tốc độ hiện tại.
# Tham số     : speed_kmh - float, tốc độ xe (km/h)
# Trả về      : Mảng numpy shape (4, 1, 2), kiểu int,
#               là tọa độ các đỉnh đa giác trong camera view.
# ==========================================================

def create_danger_zone(speed_kmh):

    # Đổi km/h sang m/s
    speed_ms = speed_kmh / 3.6

    # Khoảng dừng: 1.5 giây di chuyển ở tốc độ hiện tại
    S = speed_ms * 1.5

    # Tỉ lệ: số pixel trên mỗi mét trong bird-eye view
    pixels_per_meter = 20

    # Chiều cao vùng nguy hiểm trong bird-eye view (pixel)
    zone_height = int(S * pixels_per_meter)

    # Định nghĩa vùng hình chữ nhật trong không gian bird-eye view
    # Đáy ảnh = đầu xe, vùng mở rộng lên phía trên
    bird_zone = np.array([
        [160, 416 - zone_height],   # Góc trên trái
        [256, 416 - zone_height],   # Góc trên phải
        [256, 416],                 # Góc dưới phải
        [160, 416]                  # Góc dưới trái
    ])

    # Chiếu tọa độ bird-eye về góc nhìn camera thực tế
    camera_zone = bird_to_camera(bird_zone)

    return camera_zone.astype(int)


# ==========================================================
# Hàm         : draw_danger_zone
# Mô tả       : Vẽ đa giác vùng nguy hiểm lên frame với
#               viền đỏ và lớp phủ đỏ bán trong suốt.
# Tham số     : frame - mảng numpy (ảnh BGR để vẽ lên)
#               zone  - tọa độ đa giác từ create_danger_zone()
# Trả về      : Không có (chỉnh sửa frame trực tiếp)
# ==========================================================

def draw_danger_zone(frame, zone):

    # Vẽ viền đa giác màu đỏ
    cv2.polylines(
        frame,
        [zone],
        True,           # Đa giác khép kín
        (0, 0, 255),    # Màu đỏ (BGR)
        3               # Độ dày nét vẽ
    )

    # Tạo lớp phủ để tô màu bán trong suốt
    overlay = frame.copy()

    cv2.fillPoly(
        overlay,
        [zone],
        (0, 0, 255)     # Tô đỏ
    )

    # Pha trộn lớp phủ với frame gốc (20% đỏ, 80% gốc)
    cv2.addWeighted(
        overlay,
        0.20,   # Độ mờ lớp phủ
        frame,
        0.80,   # Độ mờ frame gốc
        0,
        frame
    )
