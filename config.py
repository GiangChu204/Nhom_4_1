# ==============================================================================
# HỆ THỐNG HỖ TRỢ LÁI XE NÂNG CAO (ADAS) — TỆP CẤU HÌNH TRUNG TÂM
# ==============================================================================
# Tệp tin   : config.py
# Mục đích  : Tập trung toàn bộ hằng số điều chỉnh vào một nơi duy nhất.
#             Nguyên tắc Ganssle: KHÔNG được rải "magic number" trong code —
#             mọi ngưỡng kỹ thuật phải có tên, kiểu dữ liệu và giải thích rõ ràng.
#
# Tác giả   : Nhóm 4
# ==============================================================================


# ------------------------------------------------------------------------------
# THÔNG SỐ CAMERA VÀ ĐẦU VÀO VIDEO
# ------------------------------------------------------------------------------

# Chiều rộng frame xử lý (pixel).
# Giá trị 416 là bội số của 32 — yêu cầu bắt buộc của kiến trúc YOLOv5/v8
# để lớp Darknet/CSP hoạt động đúng kích thước stride.
FRAME_WIDTH: int = 416

# Chiều cao frame xử lý (pixel). Giữ bằng FRAME_WIDTH để dùng lưới vuông,
# giảm sai lệch tỉ lệ khi phát hiện vật thể ở các góc khung hình.
FRAME_HEIGHT: int = 416

# Chỉ số thiết bị camera (device index cho OpenCV VideoCapture).
# 0 = camera mặc định đầu tiên trên hệ thống.
CAMERA_ID: int = 0

# Tần số khung hình mục tiêu khi ghi video hoặc đồng bộ pipeline (FPS).
# Lý do chọn 20: Cân bằng giữa độ mượt hiển thị và tải CPU trên board nhúng.
VIDEO_FPS: int = 20


# ------------------------------------------------------------------------------
# NGƯỠNG SUY LUẬN MÔ HÌNH YOLO
# ------------------------------------------------------------------------------

# Ngưỡng độ tin cậy tối thiểu để chấp nhận một kết quả phát hiện (0.0–1.0).
# Lý do chọn 0.40: Qua thực nghiệm, dưới 0.40 tỉ lệ dương tính giả tăng mạnh
# ở điều kiện ánh sáng yếu; trên 0.55 bắt đầu bỏ sót xe máy ở xa.
CONFIDENCE_THRESHOLD: float = 0.40

# Danh sách lớp đối tượng ADAS quan tâm.
# Các lớp khác trong dataset COCO (chó, ghế, v.v.) bị loại bỏ để giảm
# nhiễu cảnh báo không liên quan đến giao thông.
ADAS_CLASSES: list = [
    "person",       # Người đi bộ — ưu tiên cao nhất trong FCW
    "car",          # Ô tô con
    "truck",        # Xe tải
    "bus",          # Xe buýt
    "motorcycle",   # Xe máy
]


# ------------------------------------------------------------------------------
# THÔNG SỐ CẢNH BÁO VA CHẠM PHÍA TRƯỚC (FCW)
# ------------------------------------------------------------------------------

# Tốc độ tối thiểu để kích hoạt FCW (km/h).
# Lý do: Dưới 15 km/h (đỗ xe, nhích chậm), khoảng cách an toàn TTC rất ngắn —
# FCW sẽ báo liên tục và vô nghĩa, làm người lái bỏ qua cảnh báo thực sự.
FCW_ENABLE_SPEED: float = 15.0

# Ngưỡng thời gian va chạm (TTC — Time To Collision) để kích hoạt FCW (giây).
# Lý do chọn 1.5s: Theo ISO 22179, phản xạ phanh của người lái trung bình
# là 0.8–1.2s; thêm 0.3s dự phòng hệ thống cho tổng 1.5s.
FCW_TIME: float = 1.5


# ------------------------------------------------------------------------------
# THÔNG SỐ VẬT LÝ XE
# ------------------------------------------------------------------------------

# Chiều rộng thực tế của xe (mét), dùng để ước lượng khoảng cách từ pixel.
# Đây là chiều rộng xe cơ sở (không tính gương chiếu hậu).
CAR_WIDTH_M: float = 1.8


# ------------------------------------------------------------------------------
# THÔNG SỐ GIỚI HẠN TỐC ĐỘ
# ------------------------------------------------------------------------------

# Giới hạn tốc độ mặc định khi chưa phát hiện biển báo nào (km/h).
# Căn cứ theo Thông tư 31/2019/TT-BGTVT: tốc độ tối đa trong khu đô thị.
DEFAULT_SPEED_LIMIT: int = 50
