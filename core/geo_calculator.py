"""Module xử lý các tính toán địa lý và khoảng cách tọa độ."""

import math


def calculate_distance(
    lat1: float, lon1: float, lat2: float, lon2: float
) -> float:
    """Tính khoảng cách chính xác theo km giữa 2 tọa độ bằng công thức Haversine.

    Args:
        lat1, lon1 (float): Vĩ độ và Kinh độ của điểm xuất phát.
        lat2, lon2 (float): Vĩ độ và Kinh độ của điểm đích.

    Returns:
        float: Khoảng cách thực tế theo đơn vị kilômét (km).
    """
    # Bán kính Trái Đất tính bằng Kilômét
    earth_radius = 6371.0

    # Chuyển đổi độ sang radians
    phi1 = math.radians(lat1)
    phi2 = math.radians(lat2)
    delta_phi = math.radians(lat2 - lat1)
    delta_lambda = math.radians(lon2 - lon1)

    # Áp dụng công thức hình học Haversine
    a = (
        math.sin(delta_phi / 2) ** 2
        + math.cos(phi1) * math.cos(phi2) * math.sin(delta_lambda / 2) ** 2
    )
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))

    return earth_radius * c