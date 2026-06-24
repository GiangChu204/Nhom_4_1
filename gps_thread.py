# ==========================================================
# File        : gps_thread.py
# Tác giả     : Nhóm 4
# Mô tả       : Thread chuyên đọc dữ liệu GPS và ghi tốc độ
#               vào vùng nhớ chung mỗi giây một lần.
#
# Lưu ý       : ĐANG DÙNG TỐC ĐỘ GIẢ LẬP (35.0 km/h).
#               Để dùng GPS thật, thay bằng:
#                   lat, lon, speed = read_gps()
#                   shared.gps_speed = speed
#                   shared.latitude  = lat
#                   shared.longitude = lon
# ==========================================================

import threading
import time

import modules.shared_data as shared


# ==========================================================
# Lớp       : GPSThread
# Mô tả     : Thread cập nhật dữ liệu GPS vào shared memory
#             mỗi 1 giây. Chạy ở chế độ daemon nên tự động
#             dừng khi chương trình chính kết thúc.
# ==========================================================

class GPSThread(threading.Thread):

    # ------------------------------------------------------
    # Hàm         : __init__
    # Mô tả       : Khởi tạo thread GPS ở chế độ daemon.
    # Tham số     : Không có
    # Trả về      : Không có
    # ------------------------------------------------------

    def __init__(self):

        threading.Thread.__init__(self)

        self.daemon = True  # Tự dừng khi main thread kết thúc

    # ------------------------------------------------------
    # Hàm         : run
    # Mô tả       : Vòng lặp chính. Cập nhật shared.gps_speed
    #               mỗi 1 giây cho đến khi hệ thống dừng.
    #
    # Lưu ý       : DỮ LIỆU GIẢ — thay bằng read_gps() thật
    #               khi kết nối GPS vật lý vào hệ thống.
    # Tham số     : Không có
    # Trả về      : Không có
    # ------------------------------------------------------

    def run(self):

        while shared.running:

            # TODO: Thay bằng GPS thật khi có phần cứng
            # lat, lon, speed = read_gps()
            # shared.gps_speed = speed

            shared.gps_speed = 35.0     # Tốc độ giả lập (km/h)

            time.sleep(1)               # GPS cập nhật tần số 1 Hz
