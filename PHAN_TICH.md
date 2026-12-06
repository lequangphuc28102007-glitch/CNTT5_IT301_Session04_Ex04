# Phân tích và thiết kế: tiền điện bậc thang

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Chức năng 1 — Xem tiền điện (mục 1: Tất cả các hộ) | Lựa chọn menu phụ `1` (`str`) | Mỗi hộ một dòng: `<mã> \| <tên> \| <kWh> kWh \| <tiền>` | Menu phụ sai: `Lựa chọn không hợp lệ.` |
| Chức năng 1 — Xem tiền điện (mục 2: Chi tiết bậc của một hộ) | Lựa chọn menu phụ `2` (`str`), mã khách hàng (`str`) | Nếu dùng điện: từng dòng `Bậc <i>: <kWh> kWh = <tiền>`; nếu `0 kWh`: `Tháng này không dùng điện.` | Menu phụ sai: `Lựa chọn không hợp lệ.`; Mã không tồn tại: `Lỗi: Không có khách hàng <MÃ>` |
| Chức năng 2 — Ghi chỉ số mới | Mã khách hàng (`str`), chỉ số mới (`str`) | `Đã ghi <mã>: <kWh> kWh, <tiền>.` | Mã không có: `Lỗi: Không có khách hàng <MÃ>`; Không phải số nguyên không âm: `Lỗi: Chỉ số phải là số nguyên không âm`; Nhỏ hơn chỉ số cũ: `Lỗi: Chỉ số mới không được nhỏ hơn chỉ số cũ (<cũ>)` (dữ liệu giữ nguyên) |
| Chức năng 3 — Tổng tiền cả tổ | Lựa chọn menu chính `3` (`str`) | `Tổng tiền điện cả tổ: <tổng tiền>` | Nếu nhập sai menu chính: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |
| Chức năng 4 — Hộ dùng nhiều điện nhất | Lựa chọn menu chính `4` (`str`) | `Dùng nhiều nhất: <mã> - <tên> (<kWh> kWh)` (bằng nhau lấy hộ đứng trước) | Danh sách rỗng: `Chưa có dữ liệu khách hàng.`; Sai menu chính: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |
| Chức năng 5 — Thoát | Lựa chọn menu chính `5` (`str`) | `Đã chốt sổ ghi điện. Tạm biệt!` | Sai menu chính: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo danh sách hộ mẫu `customers = make_customers()` (4 hộ `PE001` đến `PE004`).
2. Vào vòng lặp chính:
   - Gọi `show_menu()` để in menu chính (các lựa chọn từ `1` đến `5`).
   - Đọc chuỗi lựa chọn từ người dùng (`input("Chọn chức năng (1-5): ").strip()`).
   - Nếu chọn `"1"`: in menu phụ và đọc cách xem. Chọn `"1"` thì duyệt qua từng hộ, tính `kwh = usage(c)` và `bill(kwh, TIERS)` rồi in theo định dạng; chọn `"2"` thì nhập mã khách hàng, nếu không tìm thấy thì in lỗi, nếu `kwh == 0` thì in `Tháng này không dùng điện.`, ngược lại gọi `breakdown(kwh, TIERS)` và in từng bậc; nếu chọn khác `"1"` và `"2"` thì in `Lựa chọn không hợp lệ.`.
   - Nếu chọn `"2"`: nhập mã khách hàng và chỉ số mới dạng chuỗi, gọi `update_reading(customers, code, reading_text)`. Nếu thành công thì in `Đã ghi <mã>: <kWh> kWh, <tiền>.`; nếu bắt được `ValueError` thì in `Lỗi: <nội dung lỗi>` và giữ nguyên dữ liệu cũ.
   - Nếu chọn `"3"`: tính `total_bill(customers, TIERS)` và in `Tổng tiền điện cả tổ: <tiền>`.
   - Nếu chọn `"4"`: gọi `top_user(customers)` và in `Dùng nhiều nhất: <mã> - <tên> (<kWh> kWh)` (hoặc báo danh sách rỗng nếu `None`).
   - Nếu chọn `"5"`: in `Đã chốt sổ ghi điện. Tạm biệt!` và thoát vòng lặp.
   - Các trường hợp khác: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và quay lại đầu vòng lặp.

## 3. Bốn hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| `bill` | `kwh <= 0` hoặc `tiers` rỗng trả về `0`; hoặc bậc hiện tại có giới hạn `None` trả về `kwh * unit_price`. | Tính số kWh dùng ở bậc đầu (`min(kwh, tier_limit)` nếu `kwh >= tier_limit` hoặc `kwh` nếu nhỏ hơn), nhân đơn giá bậc đầu rồi cộng với `bill(kwh - used, tiers[1:])`. | Mỗi lời gọi giảm `kwh` hoặc cắt bớt phần tử đầu của `tiers` (`tiers[1:]`), nên sẽ chạm `kwh <= 0`, gặp bậc `None`, hoặc hết danh sách bậc. |
| `breakdown` | `kwh <= 0` hoặc `tiers` rỗng trả về `[]`. | Tính bộ `(level, used_in_tier, tier_amount)` cho bậc hiện tại và ghép với `breakdown(remaining_kwh, tiers[1:], level + 1)`. | Số bậc trong `tiers` hữu hạn và `remaining_kwh` giảm dần (hoặc về `0` khi chạm bậc `None`), nên đệ quy luôn kết thúc. |
| `total_bill` | `customers` rỗng (`not customers`) trả về `0`. | Tính tiền điện của hộ đầu `bill(usage(customers[0]), tiers)` rồi cộng với `total_bill(customers[1:], tiers)`. | Mỗi bước cắt lát `customers[1:]` làm kích thước danh sách giảm đi 1 cho tới khi rỗng. |
| `top_user` | `customers` rỗng trả về `None`; `len(customers) == 1` trả về `customers[0]`. | Gọi `best_rest = top_user(customers[1:])`, so sánh `usage(customers[0]) >= usage(best_rest)` để giữ hộ đứng trước nếu bằng nhau hoặc lớn hơn, ngược lại trả `best_rest`. | Độ dài danh sách giảm 1 sau mỗi lần gọi nên luôn tiến về danh sách rỗng hoặc 1 phần tử. |

Chạy tay `bill(230, TIERS)`:

| Tầng | kWh còn lại | Bậc | kWh tính ở bậc | Tiền bậc |
|---|---|---|---|---|
| 1 | 230 | 1 (giới hạn 50, giá 1.893) | 50 | $50 \times 1.893 = 94.650$ |
| 2 | 180 | 2 (giới hạn 50, giá 1.956) | 50 | $50 \times 1.956 = 97.800$ |
| 3 | 130 | 3 (giới hạn 100, giá 2.271) | 100 | $100 \times 2.271 = 227.100$ |
| 4 | 30 | 4 (giới hạn 100, giá 2.860) | 30 | $30 \times 2.860 = 85.800$ |
| 5 | 0 | — (dừng do `kwh <= 0`) | 0 | $0$ (tổng cộng: $94.650 + 97.800 + 227.100 + 85.800 = 505.350$) |

## 4. Độ sâu đệ quy

- **Độ sâu đệ quy của `bill`**: Phụ thuộc vào **số bậc** (cụ thể bị chặn trên bởi `len(tiers)`, tối đa là 6 tầng với `TIERS` hiện tại), **không** phụ thuộc trực tiếp vào độ lớn của số `kwh` (ví dụ `100.000 kWh` vẫn chỉ đi qua tối đa 6 bậc).
- **Độ sâu đệ quy của `total_bill`**: Phụ thuộc tuyến tính vào **số lượng hộ** $n$ trong danh sách `customers` (cần $n + 1$ khung ngăn xếp đệ quy, gồm cả lời gọi trường hợp cơ sở trên danh sách rỗng). Tương tự, `top_user` có độ sâu đệ quy theo số lượng hộ $n$.
- **Tổ có 2.000 hộ**: Với $n = 2.000$ hộ, `total_bill` và `top_user` tạo khoảng $2.001$ tầng đệ quy. Giới hạn mặc định của Python (`sys.getrecursionlimit()`) thường là `1000`, nên gọi trực tiếp `total_bill` hoặc `top_user` trên danh sách 2.000 phần tử sẽ gây `RecursionError: maximum recursion depth exceeded` trừ khi tăng giới hạn đệ quy hoặc chia nhỏ/xử lý phù hợp.