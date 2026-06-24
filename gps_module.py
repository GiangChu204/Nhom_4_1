# ==========================================================
# File        : gps_module.py
# Tác giả     : Nhóm 4
# Mô tả       : Module GPS cấp thấp. Mở cổng Serial và
#               phân tích chuỗi NMEA để lấy vĩ độ, kinh độ
#               và tốc độ xe từ thiết bị GPS thật.
#
# Giao thức  : Đọc câu $GPRMC từ GPS qua thư viện pynmea2.
#               Tốc độ GPS đơn vị knot, nhân 1.852 → km/h.
# ==========================================================

import serial
import pynmea2

from config import *


# ----------------------------------------------------------
# Khởi tạo cổng Serial GPS
# ----------------------------------------------------------

gps_serial = serial.Serial(
    GPS_PORT,       # Cổng Serial, khai báo trong config (vd: "/dev/ttyUSB0")
    GPS_BAUDRATE,   # Tốc độ baud, khai báo trong config (vd: 9600)
    timeout=1       # Thời gian chờ đọc tối đa (giây)
)


# ==========================================================
# Hàm         : read_gps
# Mô tả       : Đọc một dòng từ cổng Serial GPS và phân
#               tích câu $GPRMC để lấy vị trí và tốc độ.
# Tham số     : Không có
# Trả về      : tuple (latitude, longitude, speed_kmh)
#                   latitude  - float, độ thập phân
#                   longitude - float, độ thập phân
#                   speed_kmh - float, tốc độ (km/h)
#               Trả về (0.0, 0.0, 0.0) nếu đọc/parse lỗi.
# ==========================================================

def read_gps():

    try:

        line = gps_serial.readline()

        line = line.decode(
            "utf-8",
            errors="ignore"
        )

        # Chỉ xử lý câu RMC (chứa tốc độ và vị trí)
        if "$GPRMC" in line:

            msg = pynmea2.parse(line)

            latitude = msg.latitude

            longitude = msg.longitude

            # Chuyển đổi từ knot sang km/h (1 knot = 1.852 km/h)
            speed_kmh = (
                float(msg.spd_over_grnd)
                * 1.852
            )

            return (
                latitude,
                longitude,
                speed_kmh
            )

    except:
        pass

    # Trả về giá trị an toàn nếu đọc hoặc parse thất bại
    return (
        0.0,
        0.0,
        0.0
    )
