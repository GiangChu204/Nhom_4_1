# ==========================================================
# File        : sensor_thread.py
# Tác giả     : Nhóm 4
# Mô tả       : Thread chuyên đọc dữ liệu cảm biến từ
#               Arduino qua cổng Serial USB.
#               Đọc khoảng cách siêu âm và gia tốc IMU,
#               ghi vào vùng nhớ chung để FCW sử dụng.
#
# Giao thức  : Arduino gửi một dòng CSV mỗi lần đọc:
#               "distance,ax,ay,az\n"
#               Ví dụ: "120.5,0.01,-0.02,9.81\n"
# ==========================================================

import threading
import serial
import time

import modules.shared_data as shared


# ==========================================================
# Lớp       : SensorThread
# Mô tả     : Thread đọc dữ liệu cảm biến từ Arduino
#             qua Serial với tần số ~100Hz (mỗi 10ms).
#             Chạy ở chế độ daemon.
# ==========================================================

class SensorThread(threading.Thread):

    # ------------------------------------------------------
    # Hàm         : __init__
    # Mô tả       : Mở kết nối Serial đến Arduino và
    #               cấu hình thread ở chế độ daemon.
    # Tham số     : Không có
    # Trả về      : Không có
    # ------------------------------------------------------

    def __init__(self):

        super().__init__()

        self.daemon = True

        self.ser = serial.Serial(
            "/dev/ttyACM0",     # Cổng USB Serial của Arduino trên Jetson
            115200,             # Tốc độ baud khớp với Arduino sketch
            timeout=1           # Thời gian chờ đọc tối đa (giây)
        )

    # ------------------------------------------------------
    # Hàm         : run
    # Mô tả       : Vòng lặp chính. Đọc một dòng CSV từ
    #               Arduino, tách 4 giá trị và ghi vào
    #               shared memory. Bỏ qua dòng lỗi.
    # Tham số     : Không có
    # Trả về      : Không có
    # ------------------------------------------------------

    def run(self):

        while shared.running:

            try:

                line = self.ser.readline()

                line = line.decode().strip()

                data = line.split(",")

                # Bỏ qua nếu không đủ 4 trường dữ liệu
                if len(data) != 4:
                    continue

                distance = float(data[0])   # Khoảng cách siêu âm (cm)
                ax       = float(data[1])   # Gia tốc trục X
                ay       = float(data[2])   # Gia tốc trục Y
                az       = float(data[3])   # Gia tốc trục Z

                # Ghi vào shared memory để các thread khác đọc
                shared.distance = distance
                shared.ax       = ax
                shared.ay       = ay
                shared.az       = az

            except:
                # Bỏ qua lỗi đọc (nhiễu, mất kết nối, v.v.)
                pass

            time.sleep(0.01)    # Tần số đọc ~100 Hz

    # ------------------------------------------------------
    # Hàm         : stop
    # Mô tả       : Đóng cổng Serial khi thread dừng.
    # Tham số     : Không có
    # Trả về      : Không có
    # ------------------------------------------------------

    def stop(self):

        self.ser.close()
