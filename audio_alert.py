# ==========================================================
# File        : audio_alert.py
# Tác giả     : ADAS Team
# Mô tả       : Module phát âm thanh cảnh báo cho hệ thống
#               ADAS. Phát file WAV tương ứng với mức cảnh
#               báo hiện tại. Dùng aplay (ALSA) để phát âm
#               thanh bất đồng bộ qua os.system() để không
#               chặn vòng lặp xử lý chính.
#
#
# File âm thanh:
#               sounds/collision.wav  — cảnh báo va chạm
#               sounds/lane.wav       — cảnh báo lệch làn
#               sounds/overspeed.wav  — cảnh báo vượt tốc
# ==========================================================

import os


# ==========================================================
# Hàm         : play_alert
# Mô tả       : Phát âm thanh cảnh báo tương ứng với mức
#               cảnh báo được truyền vào.
#               Âm thanh phát nền (không chặn) nhờ ký tự &.
#               Mức không xác định sẽ bị bỏ qua.
# Tham số     : level - string, mức cảnh báo từ
#                       warning_controller.get_warning_level():
#                           "EMERGENCY"    → collision.wav
#                           "LANE_WARNING" → lane.wav
#                           "OVERSPEED"    → overspeed.wav
# Trả về      : Không có
# ==========================================================

def play_alert(level):

    if level == "EMERGENCY":

        # Phát âm thanh cảnh báo va chạm (không chặn luồng chính)
        os.system("aplay sounds/collision.wav &")

    elif level == "LANE_WARNING":

        # Phát âm thanh cảnh báo lệch làn (không chặn luồng chính)
        os.system("aplay sounds/lane.wav &")

    elif level == "OVERSPEED":

        # Phát âm thanh cảnh báo vượt tốc (không chặn luồng chính)
        os.system("aplay sounds/overspeed.wav &")
