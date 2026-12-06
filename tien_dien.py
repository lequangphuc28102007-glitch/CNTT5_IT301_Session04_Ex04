"""Nghiệp vụ tính tiền điện bậc thang cho một tổ dân phố, Điện lực EVN Hà Nội.

Mỗi hộ là một list: [mã khách hàng, tên chủ hộ, chỉ số cũ, chỉ số mới] (kWh). Điện tiêu thụ = chỉ số mới - chỉ số cũ.
Bảng giá bậc thang (minh họa, chưa gồm VAT) là list các bộ (số kWh của bậc, đơn giá đồng/kWh); bậc cuối có số kWh None (không giới hạn).
Các hàm tính toán viết bằng ĐỆ QUY, không dùng vòng lặp.
"""

TIERS = [(50, 1893), (50, 1956), (100, 2271), (100, 2860), (100, 3197), (None, 3302)]
SAMPLE_CUSTOMERS = [
    ["PE001", "Nguyễn Văn Hòa", 1200, 1430],
    ["PE002", "Trần Thị Lan", 880, 920],
    ["PE003", "Lê Minh Tâm", 5040, 5440],
    ["PE004", "Đỗ Khánh Vy", 300, 300],
]


def make_customers():
    """Có sẵn. Trả về bản sao danh sách hộ mẫu."""
    return [c[:] for c in SAMPLE_CUSTOMERS]


def money(amount):
    """Có sẵn. 505350 -> "505.350đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def usage(customer):
    """Có sẵn. Số kWh tiêu thụ của một hộ."""
    return customer[3] - customer[2]


def bill(kwh, tiers):
    """Tiền điện (đồng) của kwh kWh theo bảng tiers. Đệ quy trên các bậc, không vòng lặp."""
    # Trường hợp cơ sở: hết điện tiêu thụ hoặc hết bậc giá
    if kwh <= 0 or not tiers:
        return 0

    tier_limit, unit_price = tiers[0]
    rest_tiers = tiers[1:]

    # Bậc cuối có giới hạn None: tính toàn bộ kWh còn lại
    if tier_limit is None:
        return kwh * unit_price

    # Tính phần kWh nằm trong bậc hiện tại và đệ quy cho phần còn lại
    used_in_tier = kwh if kwh < tier_limit else tier_limit
    remaining_kwh = kwh - used_in_tier
    return used_in_tier * unit_price + bill(remaining_kwh, rest_tiers)


def breakdown(kwh, tiers, level=1):
    """List bộ (bậc, số kWh, tiền) cho các bậc có dùng điện, bậc 1 trước. Đệ quy, không vòng lặp."""
    # Dừng khi không còn kWh hoặc hết bậc giá
    if kwh <= 0 or not tiers:
        return []

    tier_limit, unit_price = tiers[0]
    rest_tiers = tiers[1:]

    if tier_limit is None:
        used_in_tier = kwh
        remaining_kwh = 0
    else:
        used_in_tier = kwh if kwh < tier_limit else tier_limit
        remaining_kwh = kwh - used_in_tier

    tier_amount = used_in_tier * unit_price
    current_item = (level, used_in_tier, tier_amount)

    # Nối kết quả bậc hiện tại với kết quả đệ quy của các bậc tiếp theo
    return [current_item] + breakdown(remaining_kwh, rest_tiers, level + 1)


def total_bill(customers, tiers):
    """Tổng tiền điện của mọi hộ. Đệ quy trên list hộ, không vòng lặp."""
    if not customers:
        return 0

    first_customer = customers[0]
    rest_customers = customers[1:]
    first_amount = bill(usage(first_customer), tiers)
    return first_amount + total_bill(rest_customers, tiers)


def top_user(customers):
    """Hộ dùng nhiều kWh nhất; bằng nhau lấy hộ đứng trước; rỗng trả None. Đệ quy, không vòng lặp, không max()."""
    if not customers:
        return None

    first_customer = customers[0]
    rest_customers = customers[1:]

    if not rest_customers:
        return first_customer

    best_in_rest = top_user(rest_customers)
    # Dùng > để nếu tiêu thụ bằng nhau thì giữ first_customer (hộ đứng trước)
    if usage(first_customer) >= usage(best_in_rest):
        return first_customer
    return best_in_rest


def _find_customer_index(customers, normalized_code, index=0):
    """Tìm vị trí hộ theo mã khách hàng (đã chuẩn hóa) bằng đệ quy; không thấy trả -1."""
    if index >= len(customers):
        return -1
    if customers[index][0].strip().upper() == normalized_code:
        return index
    return _find_customer_index(customers, normalized_code, index + 1)


def update_reading(customers, code, reading_text):
    """Ghi chỉ số mới cho hộ có mã code, trả về hộ đó. Lỗi (dữ liệu giữ nguyên): "Không có khách hàng <MÃ>",
    "Chỉ số phải là số nguyên không âm", "Chỉ số mới không được nhỏ hơn chỉ số cũ (<cũ>)"."""
    normalized_code = code.strip().upper()
    customer_idx = _find_customer_index(customers, normalized_code)
    if customer_idx == -1:
        raise ValueError(f"Không có khách hàng {normalized_code}")

    raw_reading = reading_text.strip()
    # Kiểm tra chuỗi số nguyên không âm (chỉ gồm chữ số ASCII 0-9)
    if not raw_reading.isdigit():
        raise ValueError("Chỉ số phải là số nguyên không âm")

    new_reading = int(raw_reading)
    old_reading = customers[customer_idx][2]
    if new_reading < old_reading:
        raise ValueError(f"Chỉ số mới không được nhỏ hơn chỉ số cũ ({old_reading})")

    customers[customer_idx][3] = new_reading
    return customers[customer_idx]