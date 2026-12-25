"""Hàng chờ xử lý yêu cầu hoàn hàng của Lazada: hai giải pháp xếp ưu tiên nhiều tiêu chí, đổi giải pháp, đo so sánh."""
import random
import timeit


def make_queue():
    """Có sẵn. Dữ liệu mẫu: list (mã, khách VIP, số ngày chờ, giá trị đơn nghìn đồng) theo thứ tự gửi yêu cầu."""
    return [("RT1001", False, 5, 450), ("RT1002", True, 2, 1200), ("RT1003", False, 5, 980),
            ("RT1004", True, 2, 1200), ("RT1005", False, 7, 150), ("RT1006", True, 4, 300)]


def comes_first(x, y):
    """True nếu yêu cầu x đứng trước hoặc ngang y: VIP trước, chờ lâu trước, giá trị lớn trước, mã nhỏ trước.

    So từng tiêu chí bằng if, không dựng tuple khóa.
    """
    # 1. Khách VIP (True) đứng trước khách thường (False)
    if x[1] != y[1]:
        return x[1]
    # 2. Số ngày chờ lớn hơn đứng trước
    if x[2] != y[2]:
        return x[2] > y[2]
    # 3. Giá trị đơn lớn hơn đứng trước
    if x[3] != y[3]:
        return x[3] > y[3]
    # 4. Mã nhỏ hơn đứng trước; dùng <= để giữ ổn định cho Merge sort
    return x[0] <= y[0]


def _merge(left, right):
    """Trộn hai danh sách đã sắp xếp theo comes_first thành một danh sách mới."""
    merged = []
    i = 0
    j = 0
    while i < len(left) and j < len(right):
        if comes_first(left[i], right[j]):
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    if i < len(left):
        merged.extend(left[i:])
    if j < len(right):
        merged.extend(right[j:])
    return merged


def rank_v1(queue):
    """Giải pháp 1: Merge sort tự viết dùng comes_first; trả list MỚI theo thứ tự ưu tiên, không sửa queue."""
    if len(queue) <= 1:
        return list(queue)
    mid = len(queue) // 2
    left = rank_v1(queue[:mid])
    right = rank_v1(queue[mid:])
    return _merge(left, right)


def rank_v2(queue):
    """Giải pháp 2: cùng kết quả với rank_v1 bằng một lần sorted với khóa tuple (không dùng reverse)."""
    return sorted(queue, key=lambda r: (not r[1], -r[2], -r[3], r[0]))


def choose(which):
    """Trả hàm xếp của giải pháp which ("1" hoặc "2")."""
    choice = which.strip()
    if choice == "1":
        return rank_v1
    if choice == "2":
        return rank_v2
    raise ValueError("Giải pháp phải là 1 hoặc 2")


def add_request(queue, code, vip_text, days_text, value_text):
    """Thêm yêu cầu vào cuối; trả mã. Kiểm tra theo thứ tự: mã (RT và 4 chữ số), trùng mã, VIP (c/k), số ngày (0-60), giá trị (1-100000)."""
    normalized_code = code.strip().upper()
    if (
        len(normalized_code) != 6
        or not normalized_code.startswith("RT")
        or not normalized_code[2:].isdigit()
    ):
        raise ValueError("Mã yêu cầu phải có dạng RT và 4 chữ số")

    for item in queue:
        if item[0] == normalized_code:
            raise ValueError(f"Mã yêu cầu đã có: {normalized_code}")

    vip_normalized = vip_text.strip().lower()
    if vip_normalized == "c":
        is_vip = True
    elif vip_normalized == "k":
        is_vip = False
    else:
        raise ValueError("Khách VIP phải nhập c hoặc k")

    try:
        days = int(days_text.strip())
    except (ValueError, AttributeError):
        raise ValueError("Số ngày chờ phải từ 0 đến 60")
    if days < 0 or days > 60:
        raise ValueError("Số ngày chờ phải từ 0 đến 60")

    try:
        value = int(value_text.strip())
    except (ValueError, AttributeError):
        raise ValueError("Giá trị đơn phải từ 1 đến 100000 (nghìn đồng)")
    if value < 1 or value > 100000:
        raise ValueError("Giá trị đơn phải từ 1 đến 100000 (nghìn đồng)")

    queue.append((normalized_code, is_vip, days, value))
    return normalized_code


def process(queue, k_text, rank):
    """Xử lý k yêu cầu đầu theo thứ tự ưu tiên (rank là rank_v1 hoặc rank_v2): xóa khỏi queue, trả list đã xử lý.

    Các yêu cầu còn lại giữ thứ tự gửi.
    """
    n = len(queue)
    if n == 0:
        raise ValueError("Không còn yêu cầu nào")

    try:
        k = int(k_text.strip())
    except (ValueError, AttributeError):
        raise ValueError(f"Số yêu cầu phải từ 1 đến {n}")

    if k < 1 or k > n:
        raise ValueError(f"Số yêu cầu phải từ 1 đến {n}")

    ordered = rank(queue)
    handled = ordered[:k]
    handled_codes = [item[0] for item in handled]

    # Xóa đúng số lượng từng mã đã xử lý (phòng trường hợp trùng), giữ thứ tự gửi của phần còn lại
    remaining_to_remove = {}
    for code in handled_codes:
        remaining_to_remove[code] = remaining_to_remove.get(code, 0) + 1

    new_queue = []
    for item in queue:
        code = item[0]
        if remaining_to_remove.get(code, 0) > 0:
            remaining_to_remove[code] -= 1
        else:
            new_queue.append(item)

    queue[:] = new_queue
    return handled


def make_fake_queue(rng, count):
    """Có sẵn. Hàng chờ giả count yêu cầu."""
    return [("RT%06d" % k, rng.random() < 0.2, rng.randint(0, 30), rng.randint(1, 50) * 50) for k in range(count)]


def benchmark(sizes=(5000, 10000, 20000)):
    """Mỗi n một dòng (n, ms giải pháp 1, ms giải pháp 2): xếp hàng chờ giả n yêu cầu (hạt giống 8)."""
    results = []
    for n in sizes:
        rng = random.Random(8)
        sample_queue = make_fake_queue(rng, n)
        # Đo lặp 3 lần và lấy giá trị nhỏ nhất để giảm nhiễu hệ thống
        t1_sec = min(timeit.repeat(lambda: rank_v1(
            sample_queue), repeat=3, number=1))
        t2_sec = min(timeit.repeat(lambda: rank_v2(
            sample_queue), repeat=3, number=1))
        results.append((n, t1_sec * 1000.0, t2_sec * 1000.0))
    return results
