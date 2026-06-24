# ==========================================================
# File        : detection.py
# Tác giả     : Nhóm 4
# Mô tả       : Module nhận diện vật thể dùng YOLOv5
#               được tối ưu bằng TensorRT cho Jetson Nano.
#               Nạp model một lần khi khởi động, sau đó
#               cung cấp hàm detect_objects() để suy luận.
#
# Lưu ý       : TensorRT engine phải được build sẵn trên
#               Jetson trước khi chạy chương trình.
#               Kết quả trả về là danh sách vật thể gồm
#               tên lớp và tọa độ bounding box.
# ==========================================================

from yoloDet import YoloTRT

from config import *


# ----------------------------------------------------------
# Khởi tạo model (chạy một lần khi import module này)
# ----------------------------------------------------------

model = YoloTRT(
    library="yolov5/build_1/libmyplugins.so",   # Thư viện plugin TensorRT
    engine="yolov5/build_1/yolov5n.engine",     # File engine TensorRT
    conf=CONFIDENCE_THRESHOLD,                  # Ngưỡng tin cậy, từ config
    yolo_ver="v5"                               # Phiên bản YOLO
)


# ==========================================================
# Hàm         : detect_objects
# Mô tả       : Chạy suy luận YOLOv5 TensorRT trên một frame.
# Tham số     : frame - mảng numpy (ảnh BGR, kích thước 416x416)
# Trả về      : Danh sách dict, mỗi phần tử gồm:
#                   "class" - string, tên lớp vật thể
#                   "box"   - list [x1, y1, x2, y2]
# ==========================================================

def detect_objects(frame):

    detections, t = model.Inference(
        frame
    )

    return detections
