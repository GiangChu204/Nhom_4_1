# ==========================================================
# File        : shared_data.py
# Tác giả     : Nhóm 4
# Mô tả       : Vùng nhớ dùng chung giữa tất cả các thread.
#               Tất cả module đọc và ghi vào các biến này
#               để trao đổi dữ liệu mà không cần truyền
#               tham số qua lại giữa các thread.
#
# Lưu ý       : Chưa có threading.Lock().
#               Nếu xảy ra race condition, cần thêm Lock()
#               cho các biến được nhiều thread cùng ghi.
# ==========================================================


# ----------------------------------------------------------
# Điều khiển hệ thống
# ----------------------------------------------------------

running = True          # Đặt False để dừng tất cả các thread


# ----------------------------------------------------------
# Dữ liệu camera
# ----------------------------------------------------------

frame = None            # Frame mới nhất từ camera (định dạng BGR)


# ----------------------------------------------------------
# Dữ liệu nhận diện vật thể
# ----------------------------------------------------------

detections = []         # Danh sách vật thể phát hiện được từ YOLO
                        # Mỗi phần tử: {"class": str, "box": [x1,y1,x2,y2]}

yolo_fps = 0.0          # Tốc độ suy luận của YOLO (frame/giây)


# ----------------------------------------------------------
# Dữ liệu GPS
# ----------------------------------------------------------

gps_speed   = 0.0       # Tốc độ xe từ GPS (km/h)
latitude    = 0.0       # Tọa độ vĩ độ GPS
longitude   = 0.0       # Tọa độ kinh độ GPS


# ----------------------------------------------------------
# Dữ liệu cảm biến (từ Arduino qua cổng Serial)
# ----------------------------------------------------------

distance    = 999.0     # Khoảng cách từ cảm biến siêu âm (cm)
ax          = 0.0       # Gia tốc IMU trục X (m/s^2)
ay          = 0.0       # Gia tốc IMU trục Y (m/s^2)
az          = 0.0       # Gia tốc IMU trục Z (m/s^2)


# ----------------------------------------------------------
# Dữ liệu biển báo giao thông
# ----------------------------------------------------------

speed_limit = 50        # Giới hạn tốc độ hiện tại (km/h), mặc định 50
sign_type   = "NONE"    # Loại biển báo phát hiện, ví dụ: "SPEED_30"


# ----------------------------------------------------------
# Dữ liệu phát hiện làn đường
# ----------------------------------------------------------

lane_lines  = None      # Các đường làn phát hiện được từ Hough Transform
