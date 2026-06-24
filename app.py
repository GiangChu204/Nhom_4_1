# ==============================================================================
# HỆ THỐNG HỖ TRỢ LÁI XE NÂNG CAO (ADAS) - PHÂN HỆ ĐIỀU KHIỂN CHÍNH
# ==============================================================================
# Tệp tin   : app.py
# Mô tả     : Chu kỳ xử lý trung tâm (Main) điều phối luồng dữ liệu từ
#             Camera, cảm biến khoảng cách, GPS và mô hình YOLO để đưa ra
#             cảnh báo va chạm phía trước (FCW), chệch làn đường (LDW)
#             và cảnh báo quá tốc độ (Overspeed).
#

# Tác giả   : Nhóm 4

# ==============================================================================

import cv2
import time

import modules.shared_data as shared

from modules.camera_thread      import CameraThread
from modules.yolo_thread        import YOLOThread
from modules.danger_zone        import create_danger_zone, draw_danger_zone
from modules.fcw                import check_forward_collision
from modules.sensor_thread      import SensorThread
from modules.gps_thread         import GPSThread
from modules.traffic_sign       import detect_traffic_sign
from modules.speed_limit_manager import update_speed_limit, get_speed_limit
from modules.overspeed          import check_overspeed
from modules.lane_detection     import detect_lane_lines
from modules.lane_departure     import check_lane_departure
from modules.warning_controller import get_warning_level
from modules.audio_alert        import play_alert

# ------------------------------------------------------------------------------
# HẰNG SỐ CẤU HÌNH HỆ THỐNG
# Mục đích: Tập trung toàn bộ ngưỡng điều chỉnh vào một nơi duy nhất,
#           tránh "magic number" rải rác khắp code gây khó bảo trì.
# ------------------------------------------------------------------------------

# Ngưỡng tốc độ tối thiểu để kích hoạt LDW (km/h).
# Lý do: Dưới 30 km/h (nội đô, đỗ xe), tần suất thay làn cao bình thường —
# kích hoạt LDW sẽ gây báo động giả liên tục, làm người lái mất tin tưởng.
LDW_MIN_SPEED_KMH = 30

# Thời gian nghỉ (giây) khi chờ Camera Thread khởi động lần đầu.
# Lý do: Nhường CPU cho luồng phần cứng hoàn thành việc nạp driver camera.
CAMERA_INIT_WAIT_S = 0.01

# Giá trị nhỏ nhất của mẫu số khi tính FPS, tránh lỗi ZeroDivisionError.
FPS_MIN_ELAPSED_S = 0.001

# Màu sắc hiển thị OSD — định nghĩa một lần, dùng nhiều nơi (BGR format).
COLOR_RED    = (0,   0,   255)
COLOR_YELLOW = (0,   255, 255)
COLOR_GREEN  = (0,   255,   0)
COLOR_WHITE  = (255, 255, 255)
COLOR_CYAN   = (255, 255,   0)

# Trạng thái làn mặc định khi xe đang đi thẳng giữa làn.
LANE_STATUS_CENTER = "CENTER"


# ==============================================================================
# KHỞI TẠO VÀ KÍCH HOẠT CÁC LUỒNG NGOẠI VI
# Mục đích: Khởi động song song tất cả luồng I/O phần cứng trước khi vào
#           vòng lặp chính, đảm bảo dữ liệu cảm biến sẵn sàng ngay chu kỳ đầu.
# ==============================================================================
camera_thread = CameraThread()
yolo_thread   = YOLOThread()
sensor_thread = SensorThread()
gps_thread    = GPSThread()

camera_thread.start()
yolo_thread.start()
sensor_thread.start()
gps_thread.start()

try:
    # ==========================================================================
    # VÒNG LẶP ĐIỀU KHIỂN CHÍNH (MAIN CONTROL LOOP)
    # Tần suất: Phụ thuộc tốc độ xử lý YOLO (~20 FPS mục tiêu).
    # Thứ tự xử lý mỗi chu kỳ:
    #   1. Lấy frame → 2. LDW → 3. FCW → 4. Overspeed → 5. Cảnh báo → 6. OSD
    # ==========================================================================
    while True:

        # Đo mốc thời gian đầu chu kỳ để tính FPS hiển thị trên OSD.
        start_time = time.time()

        # ------------------------------------------------------------------
        # ĐỒNG BỘ KHỞI ĐỘNG: Chờ Camera Thread nạp frame đầu tiên.
        # Không dùng Event/Semaphore để giữ code đơn giản trên embedded Linux.
        # ------------------------------------------------------------------
        if shared.frame is None:
            time.sleep(CAMERA_INIT_WAIT_S)
            continue

        # Sao chép frame ra biến cục bộ để cô lập khỏi Camera Thread.
        # Lý do: shared.frame bị ghi đè liên tục — nếu dùng trực tiếp,
        # các phép tính bounding box có thể lệch do frame thay đổi giữa chừng.
        frame = shared.frame.copy()

        # Trạng thái làn mặc định (giả sử xe đang đi đúng làn).
        lane_status = LANE_STATUS_CENTER

        # ------------------------------------------------------------------
        # PHÁT HIỆN CHỆCH LÀN ĐƯỜNG (LDW)
        # Chỉ kích hoạt khi tốc độ GPS vượt ngưỡng LDW_MIN_SPEED_KMH.
        # Lý do: Xem giải thích tại định nghĩa hằng số LDW_MIN_SPEED_KMH.
        # ------------------------------------------------------------------
        if shared.gps_speed > LDW_MIN_SPEED_KMH:
            lines = detect_lane_lines(frame)

            if lines is not None:
                # Khởi tạo biên làn: left_x bắt đầu từ mép trái (0),
                # right_x bắt đầu từ mép phải (chiều rộng frame).
                left_x  = 0
                right_x = frame.shape[1]

                for line in lines:
                    x1, y1, x2, y2 = line[0]

                    # Vẽ đường biên làn lên frame để hỗ trợ debug trực tiếp.
                    cv2.line(frame, (x1, y1), (x2, y2), COLOR_GREEN, 2)

                    # Phân loại vạch kẻ dựa trên trục đối xứng dọc của frame.
                    # Vạch bên trái: lấy x lớn nhất (gần trung tâm nhất).
                    # Vạch bên phải: lấy x nhỏ nhất (gần trung tâm nhất).
                    if x1 < frame.shape[1] // 2:
                        left_x = max(left_x, x1)
                    else:
                        right_x = min(right_x, x1)

                # Tính độ lệch tâm xe so với làn và phân loại xu hướng đè vạch.
                lane_status = check_lane_departure(left_x, right_x, frame.shape[1])

        # ------------------------------------------------------------------
        # CHỤP TRẠNG THÁI CHIA SẺ (SNAPSHOT)
        # Đọc một lần duy nhất để đảm bảo tính nhất quán trong toàn bộ chu kỳ.
        # Tránh trường hợp GPS Thread cập nhật giữa chừng làm lệch kết quả FCW.
        # ------------------------------------------------------------------
        latitude   = shared.latitude
        longitude  = shared.longitude
        speed_kmh  = shared.gps_speed
        detections = shared.detections

        # ------------------------------------------------------------------
        # NHẬN DIỆN BIỂN BÁO TỐC ĐỘ VÀ CẬP NHẬT GIỚI HẠN TỐC ĐỘ
        # Máy trạng thái: Biển báo phát hiện được → cập nhật luật tốc độ.
        # Nếu không thấy biển → giữ nguyên giới hạn hiện tại.
        # ------------------------------------------------------------------
        sign = detect_traffic_sign(frame)

        SPEED_SIGN_MAP = {
            "SPEED_30": 30,
            "SPEED_50": 50,
            "SPEED_80": 80,
        }
        if sign in SPEED_SIGN_MAP:
            update_speed_limit(SPEED_SIGN_MAP[sign])

        # ------------------------------------------------------------------
        # KIỂM TRA VI PHẠM TỐC ĐỘ (OVERSPEED)
        # ------------------------------------------------------------------
        overspeed_status   = check_overspeed(shared.gps_speed)
        shared.speed_limit = get_speed_limit()

        # ------------------------------------------------------------------
        # XÂY DỰNG VÀ VẼ VÙNG NGUY HIỂM (DANGER ZONE)
        # Vùng nguy hiểm co/giãn theo tốc độ: tốc độ cao → vùng lớn hơn,
        # cho FCW nhiều thời gian phản ứng hơn (tuân thủ nguyên tắc TTC).
        # ------------------------------------------------------------------
        danger_zone = create_danger_zone(shared.gps_speed)
        draw_danger_zone(frame, danger_zone)

        # ------------------------------------------------------------------
        # CẢNH BÁO VA CHẠM PHÍA TRƯỚC (FCW — Forward Collision Warning)
        # Đánh giá nguy cơ dựa trên: khoảng cách cảm biến, tốc độ GPS,
        # và sự xuất hiện của bounding box YOLO bên trong Danger Zone.
        # ------------------------------------------------------------------
        fcw_status = check_forward_collision(
            detections,
            danger_zone,
            shared.gps_speed,
            shared.distance
        )

        # ------------------------------------------------------------------
        # TỔNG HỢP MỨC ĐỘ CẢNH BÁO
        # Bộ điều khiển trung tâm chấm điểm rủi ro tổng hợp từ FCW, LDW,
        # Overspeed rồi kích hoạt mức còi/đèn phù hợp.
        # ------------------------------------------------------------------
        warning_level = get_warning_level(fcw_status, lane_status, overspeed_status)

        # Tính FPS thực tế; giới hạn mẫu số để chặn ZeroDivisionError.
        fps = 1.0 / max(time.time() - start_time, FPS_MIN_ELAPSED_S)

        # ==========================================================================
        # LỚP HIỂN THỊ THÔNG TIN (OSD — On-Screen Display / Telemetry Overlay)
        # Mục đích: Cung cấp thông tin thời thực cho người kiểm thử và kỹ sư vận hành.
        # Thứ tự vẽ: Bounding Box → Trạng thái hệ thống → Cảnh báo nổi bật.
        # ==========================================================================

        # Vẽ bounding box và nhãn lớp cho từng đối tượng phát hiện được.
        for obj in detections:
            x1, y1, x2, y2 = map(int, obj["box"])
            cls = obj["class"]

            cv2.rectangle(frame, (x1, y1), (x2, y2), COLOR_GREEN, 2)
            cv2.putText(
                frame, cls,
                (x1, y1 - 10),
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, COLOR_GREEN, 2
            )

        # --- Dải thông tin telemetry bên trái màn hình ---
        cv2.putText(
            frame, f"FCW: {fcw_status}",
            (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.8, COLOR_RED, 2
        )
        cv2.putText(
            frame, f"Speed: {shared.gps_speed:.1f} km/h",
            (20, 80), cv2.FONT_HERSHEY_SIMPLEX, 0.8, COLOR_YELLOW, 2
        )
        cv2.putText(
            frame, f"LIMIT: {shared.speed_limit}",
            (20, 120), cv2.FONT_HERSHEY_SIMPLEX, 0.7, COLOR_YELLOW, 2
        )
        cv2.putText(
            frame, overspeed_status,
            (20, 160), cv2.FONT_HERSHEY_SIMPLEX, 0.8, COLOR_RED, 2
        )
        cv2.putText(
            frame, f"LDW: {lane_status}",
            (20, 200), cv2.FONT_HERSHEY_SIMPLEX, 0.8, COLOR_CYAN, 2
        )

        # Cảnh báo nổi bật giữa màn hình khi phát hiện chệch làn.
        if lane_status != LANE_STATUS_CENTER:
            cv2.putText(
                frame, "LANE DEPARTURE",
                (120, 120), cv2.FONT_HERSHEY_SIMPLEX, 1, COLOR_RED, 3
            )

        cv2.putText(
            frame, f"DIST: {shared.distance:.1f} cm",
            (20, 240), cv2.FONT_HERSHEY_SIMPLEX, 0.6, COLOR_YELLOW, 2
        )
        cv2.putText(
            frame, f"AX:{shared.ax:.0f}",
            (20, 280), cv2.FONT_HERSHEY_SIMPLEX, 0.6, COLOR_YELLOW, 2
        )
        cv2.putText(
            frame, f"LAT:{latitude:.4f}",
            (20, 320), cv2.FONT_HERSHEY_SIMPLEX, 0.5, COLOR_WHITE, 1
        )
        cv2.putText(
            frame, f"LON:{longitude:.4f}",
            (20, 360), cv2.FONT_HERSHEY_SIMPLEX, 0.5, COLOR_WHITE, 1
        )

except KeyboardInterrupt:
    # Thoát vòng lặp một cách có kiểm soát khi nhận tín hiệu Ctrl+C từ người vận hành.
    pass

finally:
    # Dừng tất cả luồng theo thứ tự ngược lại khởi động để tránh deadlock.
    gps_thread.stop()
    sensor_thread.stop()
    yolo_thread.stop()
    camera_thread.stop()
    cv2.destroyAllWindows()
