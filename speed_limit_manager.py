# ==========================================================
# File        : speed_limit_manager.py
# Tác giả     : Nhóm 4
# Mô tả       : Quản lý giới hạn tốc độ đường bộ hiện tại.
#               Cập nhật khi phát hiện biển báo mới,
#               và tự reset về mặc định sau thời gian timeout
#               để xử lý trường hợp xe đã ra khỏi vùng hạn chế.
#
# Hành vi     : Khi phát hiện biển báo, giới hạn được lưu
#               kèm timestamp. Nếu không thấy biển nào trong
#               SIGN_MEMORY_TIME giây, giới hạn reset về
#               giá trị mặc định (50 km/h).
# ==========================================================

import time


# ----------------------------------------------------------
# Hằng số
# ----------------------------------------------------------

SIGN_MEMORY_TIME  = 1800    # Giây trước khi giới hạn tự reset (30 phút)
DEFAULT_SPEED_LIMIT = 50    # Giới hạn tốc độ mặc định khi chưa có biển (km/h)


# ----------------------------------------------------------
# Trạng thái module
# ----------------------------------------------------------

current_speed_limit = DEFAULT_SPEED_LIMIT   # Giới hạn tốc độ đang áp dụng (km/h)
last_sign_time      = 0                     # Timestamp lần cuối cập nhật biển báo


# ==========================================================
# Hàm         : update_speed_limit
# Mô tả       : Cập nhật giới hạn tốc độ khi phát hiện
#               biển báo mới từ traffic_sign module.
# Tham số     : limit - int, giới hạn tốc độ mới (km/h)
# Trả về      : Không có
# ==========================================================

def update_speed_limit(limit):

    global current_speed_limit
    global last_sign_time

    current_speed_limit = limit

    last_sign_time = time.time()    # Ghi lại thời điểm thấy biển báo


# ==========================================================
# Hàm         : get_speed_limit
# Mô tả       : Trả về giới hạn tốc độ đang áp dụng.
#               Nếu không có biển nào trong SIGN_MEMORY_TIME
#               giây, tự reset về DEFAULT_SPEED_LIMIT.
# Tham số     : Không có
# Trả về      : int - giới hạn tốc độ hiện tại (km/h)
# ==========================================================

def get_speed_limit():

    global current_speed_limit
    global last_sign_time

    # Reset về mặc định nếu bộ nhớ biển báo đã hết hạn
    if time.time() - last_sign_time > SIGN_MEMORY_TIME:

        current_speed_limit = DEFAULT_SPEED_LIMIT

    return current_speed_limit
