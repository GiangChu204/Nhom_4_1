# ==========================================================
# File        : lane_detection.py
# Tác giả     : Nhóm
# Mô tả       : Phát hiện làn đường bằng thị giác máy tính
#               truyền thống theo pipeline:
#                   Ảnh xám → Lọc Gaussian → Canny Edge
#                   → Hough Transform → Đường làn
#               Trả về các đoạn thẳng thô để lane_departure.py
#               tiếp tục phân tích hướng lệch làn.
# ==========================================================

import cv2
import numpy as np


# ==========================================================
# Hàm         : detect_lane_lines
# Mô tả       : Phát hiện đường làn trong frame camera bằng
#               phát hiện cạnh Canny và Hough Transform.
# Tham số     : frame - mảng numpy (ảnh BGR từ camera)
# Trả về      : lines - mảng các đoạn thẳng phát hiện được
#                       shape: (N, 1, 4), mỗi hàng là
#                       [x1, y1, x2, y2]
#                       Trả về None nếu không tìm thấy đường.
# ==========================================================

def detect_lane_lines(frame):

    # Bước 1: Chuyển sang ảnh xám (Canny chỉ làm việc trên 1 kênh)
    gray = cv2.cvtColor(
        frame,
        cv2.COLOR_BGR2GRAY
    )

    # Bước 2: Làm mờ Gaussian để giảm nhiễu trước khi phát hiện cạnh
    blur = cv2.GaussianBlur(
        gray,
        (5, 5),     # Kích thước kernel 5x5
        0           # Sigma tự tính từ kích thước kernel
    )

    # Bước 3: Phát hiện cạnh Canny
    edges = cv2.Canny(
        blur,
        50,     # Ngưỡng dưới
        150     # Ngưỡng trên
    )

    # Bước 4: Hough Transform xác suất để tìm đoạn thẳng
    lines = cv2.HoughLinesP(
        edges,
        1,              # Độ phân giải khoảng cách (pixel)
        np.pi / 180,    # Độ phân giải góc (1 độ)
        50,             # Ngưỡng số phiếu tối thiểu
        minLineLength=50,   # Độ dài đoạn thẳng tối thiểu (pixel)
        maxLineGap=30       # Khoảng hở tối đa để nối đường gãy (pixel)
    )

    return lines
