"""Chương trình menu dòng lệnh hàng chờ hoàn hàng Lazada. Chạy: python main.py"""
from hoan_hang import make_queue, choose, add_request, process, benchmark


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== LAZADA - YÊU CẦU HOÀN HÀNG =====")
    print("1. Xem hàng chờ theo ưu tiên")
    print("2. Thêm yêu cầu")
    print("3. Xử lý k yêu cầu")
    print("4. Chọn giải pháp")
    print("5. Đo so sánh hai giải pháp")
    print("6. Thoát")


def show_rows(rows):
    """Có sẵn. In từng dòng "1. RT1006 | VIP | chờ 4 ngày | 300k"."""
    for k, (code, vip, days, value) in enumerate(rows, 1):
        print("%d. %s | %s | chờ %d ngày | %dk" %
              (k, code, "VIP" if vip else "thường", days, value))


def main():
    """Vòng lặp menu; bắt đầu với giải pháp 1; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    queue = make_queue()
    current_solution = "1"
    rank_func = choose(current_solution)

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-6): ").strip()

        if choice == "1":
            ranked = rank_func(queue)
            show_rows(ranked)
        elif choice == "2":
            code = input("Mã yêu cầu: ")
            vip_text = input("Khách VIP (c/k): ")
            days_text = input("Số ngày chờ: ")
            value_text = input("Giá trị đơn (nghìn đồng): ")
            try:
                added_code = add_request(
                    queue, code, vip_text, days_text, value_text)
                print(f"Đã thêm {added_code}")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "3":
            k_text = input("Số yêu cầu cần xử lý: ")
            try:
                handled = process(queue, k_text, rank_func)
                print("Đã xử lý:")
                show_rows(handled)
                print(f"Còn {len(queue)} yêu cầu")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "4":
            print("1. Merge sort tự viết")
            print("2. sorted với khóa tuple")
            which = input("Chọn giải pháp (1-2): ").strip()
            try:
                rank_func = choose(which)
                current_solution = which
                print(f"Đang dùng giải pháp {current_solution}")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "5":
            rows = benchmark()
            print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
            for n, ms_v1, ms_v2 in rows:
                print(f"{n} | {ms_v1:.1f} | {ms_v2:.1f}")
        elif choice == "6":
            print("Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")


if __name__ == "__main__":
    main()
