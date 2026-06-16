"""Hệ thống lõi điều phối và giám sát lộ trình vận tải Rikkei Logistics."""

from datetime import datetime
from core.geo_calculator import calculate_distance
from core.time_estimator import predict_eta
from utils.file_helper import create_log_dir

# Dữ liệu đẩy về từ hệ thống GPS tổng đài toàn quốc
shipments = [
    {
        "id": "TRK-001",
        "from_lat": 21.0285,
        "from_lon": 105.8542,
        "to_lat": 10.8231,
        "to_lon": 106.6297,
        "depart": "2026-06-10 08:00:00",
        "deadline": "2026-06-11 12:00:00",
    },
    {
        "id": "TRK-002",
        "from_lat": 21.0285,
        "from_lon": 105.8542,
        "to_lat": 16.0544,
        "to_lon": 108.2022,
        "depart": "2026-06-10 09:30:00",
        "deadline": "2026-06-10 15:00:00",
    },
]


def main():
    """Hàm khởi chạy phân tích, giám sát tiến độ của các chuyến xe."""
    print("====== HỆ THỐNG ĐIỀU PHỐI RIKKEI LOGISTICS =======")

    # Thao tác an toàn trên tệp tin hệ điều hành thông qua module độc lập
    create_log_dir("logs")
    print("[INFO] Khởi tạo hệ thống lưu trữ log hành trình... Thành công.")
    print("-" * 75)

    for shipment in shipments:
        # 1. Tính toán khoảng cách chính xác theo km (Công thức Haversine)
        distance = calculate_distance(
            shipment["from_lat"],
            shipment["from_lon"],
            shipment["to_lat"],
            shipment["to_lon"],
        )

        # 2. Dự báo thời gian xe đến nơi (ETA)
        eta = predict_eta(shipment["depart"], distance)

        # 3. Phân tách chuỗi deadline để so sánh logic tiến độ giao hàng
        deadline = datetime.strptime(
            shipment["deadline"], "%Y-%m-%d %H:%M:%S"
        )

        # Định dạng chuỗi hiển thị thời gian ra terminal
        eta_display = eta.strftime("%Y-%m-%d %H:%M:%S")

        # 4. Kiểm tra bẫy thời gian thực - Đưa ra cảnh báo vận tải trễ hẹn
        if eta <= deadline:
            status = "🟢 AN TOÀN (Kịp tiến độ trước deadline)"
        else:
            deadline_time = deadline.strftime("%H:%M:%S")
            status = (
                f"🔴 CẢNH BÁO (Trễ hạn! Deadline yêu cầu lúc {deadline_time})"
            )

        # In kết quả báo cáo hành trình ra Console
        print(f"[CHUYẾN XE {shipment['id']}]")
        print(f" + Khoảng cách vận chuyển: {distance:.2f} km")
        print(f" + Thời gian khởi hành: {shipment['depart']}")
        print(f" + Dự kiến cập bến (ETA): {eta_display}")
        print(f" + Trạng thái: {status}\n")

    print("========================================================")


if __name__ == "__main__":
    main()