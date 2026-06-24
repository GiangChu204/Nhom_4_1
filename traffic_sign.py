# ==========================================================
# File        : traffic_sign.py
# Tác giả     : Nhóm 4
# Mô tả       : Module nhận diện biển báo giao thông.
#               Nhận frame camera và trả về loại biển báo
#               phát hiện được.
#
# Lưu ý       : MODULE NÀY ĐANG GIẢ LẬP.
#               Nhận diện biển báo thật (CNN hoặc lọc lớp
#               YOLO) chưa được cài đặt.
#               Hiện tại trả về "SPEED_30" mỗi 10 giây
#               để giả lập xe đi qua biển báo trên đường.
# ==========================================================

import time


# ----------------------------------------------------------
# Trạng thái module
# ----------------------------------------------------------

last_change  = 0        # Thời điểm lần cuối biển báo thay đổi
current_sign = "NONE"   # Loại biển báo hiện tại


# ==========================================================
# Hàm         : detect_traffic_sign
# Mô tả       : Nhận diện biển báo trong frame camera.
#               Hiện đang giả lập — cứ 10 giây trả về
#               "SPEED_30" bất kể nội dung frame.
# Tham số     : frame - mảng numpy (ảnh BGR từ camera)
#                       Chưa được dùng (chỗ trống cho model thật)
# Trả về      : string - loại biển báo phát hiện:
#                   "NONE"     - không có biển báo
#                   "SPEED_30" - biển giới hạn 30 km/h
#                   (thêm loại khác khi có model thật)
# ==========================================================

def detect_traffic_sign(frame):

    global last_change
    global current_sign

    # TODO: Thay bằng CNN hoặc bộ phân loại biển báo thật

    # Giả lập biển báo xuất hiện mỗi 10 giây
    if time.time() - last_change > 10:

        current_sign = "SPEED_30"

        last_change = time.time()

    return current_sign
