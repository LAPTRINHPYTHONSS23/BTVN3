from core.logistics import display_logistics
from core.manager import check_duplicate_id
from utils.time_helper import calculate_eta
from utils.file_helper import ensure_log_dir
from datetime import datetime

flights = [
    {"flight_id": "RA001", "passengers": 154, "depart_time": "2026-06-15 08:00:00", "duration_min": 120},
    {"flight_id": "RA002", "passengers": 85,  "depart_time": "2026-06-15 13:30:00", "duration_min": 45}
]

while True:
    print("\n===== HỆ THỐNG ĐIỀU HÀNH BAY RIKKEI AVIATION =====")
    print("1. Hiển thị lịch trình và Thống kê hậu cần\n2. Tiếp nhận chuyến bay mới\n3. Tính thời gian hạ cánh (ETA)\n4. Khởi tạo thư mục log\n5. Thoát")
    
    try:
        choice = int(input("Nhập lựa chọn của bạn: "))
        if choice == 1:
            display_logistics(flights)
        elif choice == 2:
            # Code nhập và xử lý ở đây (dùng try-except cho date format)
            pass 
        elif choice == 3:
            fid = input("Nhập mã chuyến bay: ").upper()
            # Logic tìm chuyến bay và gọi calculate_eta
        elif choice == 4:
            ensure_log_dir("aviation_logs")
        elif choice == 5:
            print("Cảm ơn kỹ sư đã sử dụng hệ thống!")
            break
    except ValueError:
        print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")