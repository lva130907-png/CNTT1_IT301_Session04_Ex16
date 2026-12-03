
"""Đếm số cách chọn ô quà trong trò chơi "Mở hộp may mắn" của ví MoMo."""

from functools import lru_cache


@lru_cache(maxsize=None)
def _choose_recursive(n, k):
    """Công thức Pascal có ghi nhớ, thời gian O(n*k), bộ nhớ O(n*k)."""

    if k == 0 or k == n:
        return 1

    return _choose_recursive(n - 1, k - 1) + _choose_recursive(n - 1, k)


def choose_count_v1(n, k):
    """Đếm bằng đệ quy có ghi nhớ, k ngoài khoảng 0..n trả về 0."""

    if n < 0 or k < 0 or k > n:
        return 0

    return _choose_recursive(n, k)


def choose_count_v2(n, k):
    """Đếm bằng công thức tổ hợp và vòng lặp, thời gian O(min(k, n-k)), bộ nhớ O(1)."""

    if n < 0 or k < 0 or k > n:
        return 0

    if k == 0 or k == n:
        return 1

    # Chọn k nhỏ hơn để giảm số lần lặp
    k = min(k, n - k)

    result = 1

    for i in range(1, k + 1):
        result = result * (n - i + 1) // i

    return result


@lru_cache(maxsize=None)
def prize_message(n, k):
    """Tạo thông báo trò chơi, sử dụng giải pháp 2 để tính nhanh."""

    if n <= 0 or k <= 0:
        return "Dữ liệu trò chơi không hợp lệ."

    if k > n:
        return f"Không đủ ô: cần chọn {k} ô nhưng chỉ có {n} ô."

    count = choose_count_v2(n, k)

    return f"Có {count} cách chọn {k} ô trong {n} ô."


if __name__ == "__main__":
    print(prize_message(5, 2))
    print(prize_message(10, 10))
    print(prize_message(4, 6))
    print(prize_message(0, 1))
    print(prize_message(40, 20))
    print(prize_message(60, 30))
