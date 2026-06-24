# ==========================================================
# File        : lane_departure.py
# Tác giả     : Nhóm 4
# Mô tả       : Module cảnh báo lệch làn đường.
#               Nhận vị trí X của làn trái và làn phải,
#               so sánh với trung tâm frame để xác định
#               xe có đang lệch khỏi làn hay không.
#
# Thuật toán  : Tính hai tỉ lệ chuẩn hóa:
#                   AC = khoảng cách từ trung tâm đến làn trái
#                   BC = khoảng cách từ trung tâm đến làn phải
#               Cả hai chia cho nửa chiều rộng frame (0.0~1.0).
#               AC quá nhỏ → xe đang lệch TRÁI
#               BC quá nhỏ → xe đang lệch PHẢI
# ==========================================================

from config import *


# ==========================================================
# Hàm         : check_lane_departure
# Mô tả       : Xác định hướng lệch làn bằng cách so sánh
#               vị trí làn đường với trung tâm frame.
# Tham số     : left_x      - int, tọa độ X của làn trái (pixel)
#               right_x     - int, tọa độ X của làn phải (pixel)
#               frame_width - int, chiều rộng frame (pixel)
# Trả về      : string - hướng lệch làn:
#                   "LEFT"   - xe đang lệch sang trái
#                   "RIGHT"  - xe đang lệch sang phải
#                   "CENTER" - xe đang đi giữa làn
# ==========================================================

def check_lane_departure(
    left_x,
    right_x,
    frame_width
):

    center = frame_width / 2

    # Khoảng cách chuẩn hóa từ trung tâm đến làn trái (0.0 đến 1.0)
    AC = abs(center - left_x) / center

    # Khoảng cách chuẩn hóa từ trung tâm đến làn phải (0.0 đến 1.0)
    BC = abs(right_x - center) / center

    # Lệch trái: làn trái quá gần trung tâm, làn phải xa
    if (
        AC < LANE_D1
        and
        BC > LANE_D2
    ):
        return "LEFT"

    # Lệch phải: làn phải quá gần trung tâm, làn trái xa
    if (
        AC > LANE_D2
        and
        BC < LANE_D1
    ):
        return "RIGHT"

    return "CENTER"
