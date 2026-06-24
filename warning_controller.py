# ==========================================================
# File        : warning_controller.py
# Tác giả     : Nhóm 4
# Mô tả       : Module điều phối cảnh báo trung tâm của ADAS.
#               Nhận trạng thái từ tất cả các module con
#               (FCW, lệch làn, vượt tốc) và trả về một
#               mức cảnh báo thống nhất duy nhất.
#
# Thứ tự ưu tiên:
#               1. EMERGENCY    — va chạm phía trước (cao nhất)
#               2. LANE_WARNING — lệch làn đường
#               3. OVERSPEED    — vượt giới hạn tốc độ
#               4. NORMAL       — không có cảnh báo (thấp nhất)
# ==========================================================


# ==========================================================
# Hàm         : get_warning_level
# Mô tả       : Tổng hợp trạng thái tất cả module ADAS thành
#               một mức cảnh báo đầu ra theo thứ tự ưu tiên.
# Tham số     : fcw_status       - string từ fcw.py:
#                                  "SAFE" | "WARNING" | "DANGER"
#               lane_status      - string từ lane_departure.py:
#                                  "CENTER" | "LEFT" | "RIGHT"
#               overspeed_status - string từ overspeed.py:
#                                  "NORMAL" | "OVERSPEED"
# Trả về      : string - mức cảnh báo thống nhất:
#                   "EMERGENCY"    - nguy cơ va chạm sắp xảy ra
#                   "LANE_WARNING" - xe đang lệch khỏi làn
#                   "OVERSPEED"    - đang vượt giới hạn tốc độ
#                   "NORMAL"       - tất cả hệ thống an toàn
# ==========================================================

def get_warning_level(
    fcw_status,
    lane_status,
    overspeed_status
):

    # Ưu tiên 1: Nguy cơ va chạm — ghi đè tất cả cảnh báo khác
    if fcw_status == "DANGER":

        return "EMERGENCY"

    # Ưu tiên 2: Cảnh báo lệch làn
    if lane_status != "CENTER":

        return "LANE_WARNING"

    # Ưu tiên 3: Cảnh báo vượt tốc
    if overspeed_status == "OVERSPEED":

        return "OVERSPEED"

    # Không có cảnh báo nào đang hoạt động
    return "NORMAL"
