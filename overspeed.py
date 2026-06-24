# ==========================================================
# File        : overspeed.py
# Tác giả     : Nhóm 4
# Mô tả       : Module phát hiện vượt tốc độ cho phép.
#               So sánh tốc độ xe hiện tại với giới hạn tốc độ
#               đang áp dụng từ speed_limit_manager và trả về
#               trạng thái cảnh báo.
# ==========================================================

from modules.speed_limit_manager import get_speed_limit


# ==========================================================
# Hàm         : check_overspeed
# Mô tả       : So sánh tốc độ hiện tại với giới hạn cho phép
#               và xác định xe có đang vượt tốc không.
# Tham số     : speed - float, tốc độ xe hiện tại (km/h)
#                       thường lấy từ shared.gps_speed
# Trả về      : string - trạng thái tốc độ:
#                   "OVERSPEED" - tốc độ vượt quá giới hạn
#                   "NORMAL"    - tốc độ trong phạm vi cho phép
# ==========================================================

def check_overspeed(speed):

    limit = get_speed_limit()

    if speed > limit:

        return "OVERSPEED"

    return "NORMAL"
