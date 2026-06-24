# ==========================================================
# File        : fcw.py
# Tác giả     : Nhóm 4
# Mô tả       : Module Cảnh báo Va chạm Phía trước (FCW).
#               Kiểm tra xem vật thể phát hiện được có nằm
#               trong vùng nguy hiểm phía trước xe không.
#               Phân loại mức nguy hiểm dựa trên khoảng cách
#               từ cảm biến siêu âm.
#
# Logic       : Với mỗi xe/người phát hiện được, kiểm tra
#               điểm đáy-giữa của bounding box có nằm trong
#               đa giác vùng nguy hiểm không. Nếu có, dùng
#               khoảng cách siêu âm để phân loại mức cảnh báo.
# ==========================================================

import cv2

from config import *


# ----------------------------------------------------------
# Hằng số
# ----------------------------------------------------------

# Các lớp vật thể kích hoạt FCW (chỉ vật thể liên quan giao thông)
FCW_TARGET_CLASSES = [
    "person",
    "car",
    "truck",
    "bus",
    "motorcycle"
]


# ==========================================================
# Hàm         : point_inside_zone
# Mô tả       : Kiểm tra một điểm 2D có nằm trong hoặc trên
#               biên của đa giác hay không (dùng OpenCV).
# Tham số     : point - tuple (x, y) tọa độ pixel
#               zone  - mảng numpy các đỉnh đa giác
# Trả về      : bool - True nếu điểm trong hoặc trên biên
# ==========================================================

def point_inside_zone(point, zone):

    result = cv2.pointPolygonTest(
        zone,
        point,
        False   # measureDist=False: chỉ kiểm tra trong/ngoài
    )

    return result >= 0  # >= 0 nghĩa là trong hoặc trên biên


# ==========================================================
# Hàm         : check_forward_collision
# Mô tả       : Đánh giá trạng thái FCW dựa trên vật thể
#               phát hiện, vùng nguy hiểm, tốc độ và khoảng cách.
# Tham số     : detections - list dict từ YOLO,
#                            mỗi phần tử có "class" và "box"
#               zone       - đa giác vùng nguy hiểm (từ danger_zone.py)
#               speed_kmh  - float, tốc độ hiện tại (km/h)
#               distance   - float, khoảng cách siêu âm (cm)
# Trả về      : string - trạng thái FCW:
#                   "SAFE"    - không có mối nguy
#                   "WARNING" - vật thể trong vùng, cách >= 150 cm
#                   "DANGER"  - vật thể trong vùng, cách < 150 cm
# ==========================================================

def check_forward_collision(
    detections,
    zone,
    speed_kmh,
    distance
):

    # FCW chỉ kích hoạt khi xe đạt tốc độ tối thiểu
    if speed_kmh < FCW_ENABLE_SPEED:

        return "SAFE"

    for obj in detections:

        cls = obj["class"]

        # Bỏ qua các vật thể không liên quan giao thông
        if cls not in FCW_TARGET_CLASSES:
            continue

        x1, y1, x2, y2 = map(int, obj["box"])

        # Dùng điểm đáy-giữa của bounding box làm điểm tiếp đất
        bottom_center = (
            int((x1 + x2) / 2),
            y2
        )

        inside = point_inside_zone(bottom_center, zone)

        if inside:

            # Gần → DANGER, xa hơn → WARNING
            if distance < 150:

                return "DANGER"

            return "WARNING"

    return "SAFE"
