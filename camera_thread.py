# ==========================================================
# File        : camera_thread.py
# Tác giả     : Nhóm 4
# Mô tả       : Thread chuyên đọc frame từ camera liên tục.
#               Ghi frame mới nhất vào shared_data.frame
#               để các thread khác (YOLO, lane detection)
#               có thể đọc và xử lý.
# ==========================================================

import cv2
import threading

import modules.shared_data as shared

from config import *


# ==========================================================
# Lớp       : CameraThread
# Mô tả     : Thread mở camera và đọc frame trong vòng lặp
#             cho đến khi hệ thống dừng lại.
# ==========================================================

class CameraThread(threading.Thread):

    # ------------------------------------------------------
    # Hàm         : __init__
    # Mô tả       : Khởi tạo kết nối camera và cấu hình
    #               độ phân giải theo config.
    # Tham số     : Không có
    # Trả về      : Không có
    # ------------------------------------------------------

    def __init__(self):

        super().__init__()

        self.cap = cv2.VideoCapture(
            CAMERA_ID       # ID camera, lấy từ config
        )

        self.cap.set(
            cv2.CAP_PROP_FRAME_WIDTH,
            FRAME_WIDTH     # Chiều rộng frame, lấy từ config
        )

        self.cap.set(
            cv2.CAP_PROP_FRAME_HEIGHT,
            FRAME_HEIGHT    # Chiều cao frame, lấy từ config
        )

    # ------------------------------------------------------
    # Hàm         : run
    # Mô tả       : Vòng lặp chính của thread. Đọc frame
    #               từ camera và ghi vào shared_data.frame.
    #               Chạy cho đến khi shared.running = False.
    # Tham số     : Không có
    # Trả về      : Không có
    # ------------------------------------------------------

    def run(self):

        while shared.running:

            ret, frame = self.cap.read()

            if ret:

                shared.frame = frame    # Cập nhật frame mới nhất

    # ------------------------------------------------------
    # Hàm         : stop
    # Mô tả       : Giải phóng tài nguyên camera khi dừng.
    # Tham số     : Không có
    # Trả về      : Không có
    # ------------------------------------------------------

    def stop(self):

        self.cap.release()
