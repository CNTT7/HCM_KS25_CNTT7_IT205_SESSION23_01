"""Module dự đoán và ước tính thời gian vận chuyển logistics."""

from datetime import datetime, timedelta


def predict_eta(
    departure_str: str, distance_km: float, speed: float = 60.0
) -> datetime:
    """Dự toán thời gian dự kiến cập bến (ETA) dựa trên khoảng cách và vận tốc.

    Args:
        departure_str (str): Chuỗi thời gian khởi hành Định dạng 'YYYY-MM-DD
          HH:MM:SS'.
        distance_km (float): Khoảng cách di chuyển tính bằng km.
        speed (float): Vận tốc trung bình của xe chạy (km/h). Mặc định 60km/h.

    Returns:
        datetime: Đối tượng datetime đại diện cho thời gian cập bến dự kiến.
    """
    # Phân tách và ép kiểu chuỗi thành đối tượng datetime chuyên dụng
    departure_time = datetime.strptime(departure_str, "%Y-%m-%d %H:%M:%S")

    # Tính toán số giờ cần thiết để di chuyển
    hours_needed = distance_km / speed

    # Trả về kết quả cộng tịnh tiến thời gian thực tế
    return departure_time + timedelta(hours=hours_needed)
