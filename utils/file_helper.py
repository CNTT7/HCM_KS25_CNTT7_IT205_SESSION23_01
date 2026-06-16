"""Module hỗ trợ các thao tác tương tác với hệ thống tệp tin (File System)."""

import os


def create_log_dir(dir_name: str = "logs") -> bool:
    """Tự động kiểm tra và tạo thư mục lưu trữ file log hành trình.

    Tránh lỗi FileExistsError bằng cách kiểm tra sự tồn tại trước khi tạo.

    Args:
        dir_name (str): Tên thư mục cần tạo. Mặc định là 'logs'.

    Returns:
        bool: True nếu tạo mới thành công, False nếu thư mục đã tồn tại.
    """
    if not os.path.exists(dir_name):
        os.makedirs(dir_name)
        return True
    return False

