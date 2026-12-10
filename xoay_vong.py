"""Xoay vòng danh sách tài xế ưu tiên tại điểm đón sân bay của GrabCar."""


def rotate_v1(drivers, k):
    """List MỚI sau khi xoay drivers sang trái k bước (k âm: sang phải); không sửa drivers."""
    result = drivers.copy()
    if not result:
        return result

    if k >= 0:
        for _ in range(k):
            first_driver = result.pop(0)
            result.append(first_driver)
    else:
        for _ in range(-k):
            last_driver = result.pop()
            result.insert(0, last_driver)

    return result


def rotate_v2(drivers, k):
    """Cùng kết quả với rotate_v1, cài theo giải pháp thứ hai."""
    n = len(drivers)
    if n == 0:
        return []

    steps = k % n

    return drivers[steps:] + drivers[:steps]


def next_round_message(drivers, k):
    """Thông báo lượt ưu tiên sau k lượt, dùng giải pháp đã chọn."""
    if not drivers:
        return "Chưa có tài xế nào trong hàng."

    result = rotate_v2(drivers, k)

    first_driver = result[0]
    next_drivers = ", ".join(result[1:3])

    return (f"Sau {k} lượt, tài xế ưu tiên: {first_driver}, tiếp theo: {next_drivers}")


if __name__ == "__main__":
    drivers = ["An", "Bình", "Chi", "Dũng", "Em"]
    print(rotate_v2(drivers, 2))
    print(next_round_message(drivers, 2))
    print(next_round_message(drivers, 7))
    print(next_round_message(drivers, -1))
    print(next_round_message([], 3))
    fleet = [f"TX{k}" for k in range(100000)]
    print(next_round_message(fleet, 99999), "| danh sách gốc:", fleet[0])
