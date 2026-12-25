# Phân tích và thiết kế: hàng chờ hoàn hàng Lazada

## 1. Input / Output

| Chức năng                    | Dữ liệu nhập (kiểu)                                                                                            | Kết quả in ra khi hợp lệ                                                                                                     | Thông báo trong các bẫy                                                                                                                                                                                                                                                          |
| ---------------------------- | -------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1. Xem hàng chờ theo ưu tiên | Chọn menu: `"1"` (str)                                                                                         | Danh sách yêu cầu đã xếp theo giải pháp hiện tại, dạng: `<stt>. <mã> \| <VIP/thường> \| chờ <ngày> ngày \| <giá trị>k`       | Hàng chờ trống: không in dòng nào (hoặc in rỗng); xếp không làm thay đổi thứ tự gốc của `queue`                                                                                                                                                                                  |
| 2. Thêm yêu cầu              | Chọn menu: `"2"`; `mã` (str), `VIP` (str: `"c"`/`"k"`), `số ngày chờ` (str ép int), `giá trị đơn` (str ép int) | `Đã thêm <mã>` (thêm tuple vào cuối `queue`)                                                                                 | Sai định dạng mã: `Lỗi: Mã yêu cầu phải có dạng RT và 4 chữ số`<br>Trùng mã: `Lỗi: Mã yêu cầu đã có: <mã>`<br>Sai VIP: `Lỗi: Khách VIP phải nhập c hoặc k`<br>Sai ngày: `Lỗi: Số ngày chờ phải từ 0 đến 60`<br>Sai giá trị: `Lỗi: Giá trị đơn phải từ 1 đến 100000 (nghìn đồng)` |
| 3. Xử lý k yêu cầu           | Chọn menu: `"3"`; `k` (str ép int)                                                                             | In `Đã xử lý:`, danh sách `k` yêu cầu ưu tiên cao nhất, xóa khỏi `queue` (phần còn lại giữ thứ tự gửi), in `Còn <n> yêu cầu` | Hàng chờ trống: `Lỗi: Không còn yêu cầu nào`<br>`k` không phải số hoặc `< 1` hoặc `> n`: `Lỗi: Số yêu cầu phải từ 1 đến <n>`                                                                                                                                                     |
| 4. Chọn giải pháp            | Chọn menu: `"4"`; `chọn` (str: `"1"` hoặc `"2"`)                                                               | `Đang dùng giải pháp <1 hoặc 2>`                                                                                             | Nhập khác `"1"`, `"2"`: `Lỗi: Giải pháp phải là 1 hoặc 2`                                                                                                                                                                                                                        |
| 5. Đo so sánh hai giải pháp  | Chọn menu: `"5"` (str)                                                                                         | Bảng thời gian chạy (ms) cho `n = 5000, 10000, 20000`:<br>`n \| giải pháp 1 (ms) \| giải pháp 2 (ms)`                        | Không có lỗi nhập liệu; đảm bảo giải pháp 1 chạy xong 20.000 phần tử trong vòng 3 giây                                                                                                                                                                                           |
| 6. Thoát                     | Chọn menu: `"6"` (str)                                                                                         | `Tạm biệt!` và kết thúc chương trình                                                                                         | Nhập menu ngoài `"1"`-`"6"`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.`                                                                                                                                                                                               |

## 2. Luồng chương trình

1. **Khởi tạo trạng thái ban đầu**
   - Tạo hàng chờ mẫu `queue = make_queue()`.
   - Đặt giải pháp mặc định là `"1"` và gán `rank_func = choose("1")` (`rank_v1`).

2. **Hiển thị menu và nhận lựa chọn**
   - Gọi `show_menu()` để in menu 6 chức năng.
   - Đọc `choice = input("Chọn chức năng (1-6): ").strip()`.

3. **Rẽ nhánh theo chức năng đã chọn**
   - **Bước 3.1 — Chọn `1` (Xem hàng chờ theo ưu tiên):** Gọi `ranked = rank_func(queue)` (không làm đổi `queue`), sau đó in danh sách bằng `show_rows(ranked)`.
   - **Bước 3.2 — Chọn `2` (Thêm yêu cầu):** Nhập mã, VIP, số ngày chờ, giá trị đơn; gọi `add_request(...)`. Nếu hợp lệ thì in `Đã thêm <mã>`, nếu có `ValueError` thì in `Lỗi: <thông báo>`.
   - **Bước 3.3 — Chọn `3` (Xử lý k yêu cầu):** Nhập `k_text`, gọi `process(queue, k_text, rank_func)`. Nếu hợp lệ thì in `Đã xử lý:`, danh sách đã xử lý, và `Còn <n> yêu cầu`; nếu có `ValueError` thì in `Lỗi: <thông báo>`.
   - **Bước 3.4 — Chọn `4` (Chọn giải pháp):** In 2 lựa chọn giải pháp, đọc `which` và gọi `choose(which)`. Nếu hợp lệ thì cập nhật `rank_func` và in `Đang dùng giải pháp <1 hoặc 2>`; nếu có `ValueError` thì in `Lỗi: <thông báo>`.
   - **Bước 3.5 — Chọn `5` (Đo so sánh hai giải pháp):** Gọi `benchmark()`, in tiêu đề `n | giải pháp 1 (ms) | giải pháp 2 (ms)` và từng dòng kết quả.
   - **Bước 3.6 — Chọn `6` (Thoát):** In `Tạm biệt!` và thoát khỏi vòng lặp.
   - **Bước 3.7 — Lựa chọn khác:** In `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.` và giữ nguyên chương trình.

4. **Lặp lại chu trình**
   - Quay lại **Bước 2** sau mỗi lượt xử lý (trừ khi đã chọn `6`), đảm bảo mọi lỗi dữ liệu đều được bắt gọn và không làm dừng chương trình.

## 3. Hai giải pháp: ý tưởng, hình, mã giả

### Giải pháp 1: Merge sort tự viết (`rank_v1` + `comes_first`)

- **Ý tưởng:** Chia đôi danh sách đệ quy cho đến khi mỗi nửa còn 0 hoặc 1 phần tử, rồi trộn hai nửa đã sắp xếp thành một list mới theo hàm `comes_first(x, y)`. Không sửa danh sách gốc `queue`.

- **Hàm `comes_first(x, y)` so từng tiêu chí bằng `if` (không dựng tuple khóa):**
  - `if x[1] != y[1]: return x[1]` (VIP `True` đứng trước thường `False`).
  - `if x[2] != y[2]: return x[2] > y[2]` (số ngày chờ lớn hơn đứng trước).
  - `if x[3] != y[3]: return x[3] > y[3]` (giá trị đơn lớn hơn đứng trước).
  - `return x[0] <= y[0]` (mã nhỏ hơn đứng trước; dùng `<=` để giữ tính ổn định khi bằng nhau cả 4 tiêu chí).

- **Hình xếp 6 yêu cầu mẫu (`make_queue()`):**

```text
Gốc: [RT1001, RT1002, RT1003, RT1004, RT1005, RT1006]
    -> Chia: [RT1001, RT1002, RT1003] | [RT1004, RT1005, RT1006]
    -> Trộn trái: [RT1002, RT1003, RT1001]
    -> Trộn phải: [RT1006, RT1004, RT1005]
    -> Trộn cuối: [RT1006, RT1002, RT1004, RT1005, RT1003, RT1001]
       1. RT1006 | VIP | chờ 4 ngày | 300k
       2. RT1002 | VIP | chờ 2 ngày | 1200k
       3. RT1004 | VIP | chờ 2 ngày | 1200k
       4. RT1005 | thường | chờ 7 ngày | 150k
       5. RT1003 | thường | chờ 5 ngày | 980k
       6. RT1001 | thường | chờ 5 ngày | 450k
```

- **Mã giả:**

```text
Hàm comes_first(x, y):
    Nếu x[1] != y[1]: tra x[1]
    Nếu x[2] != y[2]: tra x[2] > y[2]
    Nếu x[3] != y[3]: tra x[3] > y[3]
    Trả x[0] <= y[0]

Hàm rank_v1(queue):
    Nếu len(queue) <= 1: tra list(queue)
    mid = len(queue) // 2
    left = rank_v1(queue[:mid])
    right = rank_v1(queue[mid:])
    Trả trộn(left, right, comes_first)
```

### Giải pháp 2: `sorted` với khóa tuple (`rank_v2`)

- **Ý tưởng:** Gọi một lần `sorted(queue, key=lambda r: (not r[1], -r[2], -r[3], r[0]))` để trả về danh sách mới theo đúng thứ tự ưu tiên mà không sửa `queue` gốc và không dùng `reverse=True` (vì `reverse=True` sẽ đảo luôn chiều của mã yêu cầu `r[0]`).

- **Giải thích `not r[1]` đưa VIP lên trước:** Trong Python, `False` tương đương `0` và `True` tương đương `1`, nên `False < True`. Khi dùng `not r[1]`, khách VIP (`True`) thành `False` (`0`), khách thường (`False`) thành `True` (`1`); nhờ vậy `sorted` (mặc định tăng dần) đưa VIP lên trước.

- **Các thành phần khóa còn lại:** `-r[2]` đưa số ngày chờ lớn lên trước, `-r[3]` đưa giá trị đơn lớn lên trước, `r[0]` giữ mã yêu cầu nhỏ lên trước.

- **Hình xếp 6 yêu cầu mẫu (khóa -> thứ tự):**

```text
RT1006: (False, -4, -300,  "RT1006")  # 1
RT1002: (False, -2, -1200, "RT1002")  # 2
RT1004: (False, -2, -1200, "RT1004")  # 3
RT1005: (True,  -7, -150,  "RT1005")  # 4
RT1003: (True,  -5, -980,  "RT1003")  # 5
RT1001: (True,  -5, -450,  "RT1001")  # 6
```

- **Mã giả:**

```text
Hàm rank_v2(queue):
    Trả sorted(queue, key=lambda r: (not r[1], -r[2], -r[3], r[0]))
```

## 4. So sánh 5 tiêu chí và số đo

| Tiêu chí                 | Giải pháp 1                                                                                          | Giải pháp 2                                                                              |
| ------------------------ | ---------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------- |
| Tốc độ                   | Chậm hơn khoảng 4,9 đến 7,1 lần do đệ quy, cắt lát danh sách và gọi hàm `comes_first` ở tầng Python. | Nhanh hơn rõ rệt (3,7 ms, 8,7 ms, 24,7 ms), dù cùng độ phức tạp O(n log n).              |
| Bộ nhớ                   | Tốn O(n) bộ nhớ phụ cho các danh sách con khi chia đệ quy và danh sách kết quả khi trộn.             | Tốn O(n) bộ nhớ phụ cho danh sách khóa tuple tạm và bộ đệm của Timsort.                  |
| Độ dễ đọc                | Dài hơn, cần đọc kỹ phần chia đôi, trộn và thứ tự điều kiện trong `comes_first`.                     | Rất gọn (1 dòng), thể hiện trực quan thứ tự các tiêu chí ngay trong tuple khóa.          |
| Dễ bảo trì khi thêm luật | Linh hoạt khi có luật rẽ nhánh phức tạp hoặc điều kiện phụ thuộc nhiều trường.                       | Dễ với luật số/logic đơn giản; khó hơn nếu phải viết công thức khóa phức tạp.            |
| Phù hợp bối cảnh         | Phù hợp khi cần kiểm soát thuật toán hoặc mở rộng luật so sánh đặc thù trong tương lai.              | Phù hợp nhất cho vận hành thực tế với 4 tiêu chí hiện tại nhờ tốc độ cao và ít mã nguồn. |

| n     | giải pháp 1 (ms) | giải pháp 2 (ms) |
| ----- | ---------------- | ---------------- |
| 5000  | 26.3             | 3.7              |
| 10000 | 55.1             | 8.7              |
| 20000 | 121.8            | 24.7             |

Phiên bản Python, máy đo: Python 3.14, Windows 10

Vì sao `sorted` nhanh hơn dù cùng O(n log n):

- Vòng lặp so sánh và sắp xếp chính của `sorted` (Timsort) chạy trong mã C của CPython, tránh chi phí thông dịch bytecode ở từng bước.
- Khóa tuple chỉ được dựng một lần cho mỗi phần tử trước khi xếp, trong khi `rank_v1` gọi hàm `comes_first` và tạo danh sách tạm lặp lại qua các tầng đệ quy.
- Cả hai giải pháp đều đạt yêu cầu hiệu năng (20.000 phần tử mất 121,8 ms, thấp hơn nhiều so với giới hạn 3 giây).

## 5. Lựa chọn

- Chọn **Giải pháp 2 (`sorted` với khóa tuple)** làm giải pháp mặc định cho hệ thống xử lý yêu cầu hoàn hàng Lazada vì tốc độ cao hơn rõ rệt trên cả 3 mức `n` (nhanh hơn khoảng 7,1 lần ở `n = 5000`, 6,3 lần ở `n = 10000` và 4,9 lần ở `n = 20000`), mã ngắn gọn, dễ kiểm thử và vẫn giữ nguyên kết quả khớp với Giải pháp 1. Giải pháp 1 vẫn được giữ lại trong `hoan_hang.py` để có thể chuyển đổi nhanh qua chức năng 4 khi cần mở rộng luật so sánh.
