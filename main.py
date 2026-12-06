"""Chương trình menu dòng lệnh tiền điện tổ dân phố. Chạy: python main.py"""
from tien_dien import TIERS, make_customers, money, usage, bill, breakdown, total_bill, top_user, update_reading


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== EVN HÀ NỘI - TIỀN ĐIỆN TỔ DÂN PHỐ 12 =====")
    print("1. Xem tiền điện")
    print("2. Ghi chỉ số mới")
    print("3. Tổng tiền cả tổ")
    print("4. Hộ dùng nhiều điện nhất")
    print("5. Thoát")


def _print_breakdown_lines(items):
    """In từng dòng chi tiết bậc theo định dạng yêu cầu."""
    for level, kwh, amount in items:
        print(f"Bậc {level}: {kwh} kWh = {money(amount)}")


def _find_customer_by_code(customers, code):
    """Tìm hộ theo mã (không phân biệt chữ hoa/thường); trả về hộ hoặc None."""
    target = code.strip().upper()
    for customer in customers:
        if customer[0].strip().upper() == target:
            return customer
    return None


def view_menu(customers):
    """Chức năng 1, menu phụ: 1 mọi hộ "<mã> | <tên> | <kWh> kWh | <tiền>"; 2 chi tiết từng bậc của một hộ."""
    print("1. Tất cả các hộ  2. Chi tiết bậc của một hộ")
    sub_choice = input("Chọn cách xem: ").strip()

    if sub_choice == "1":
        for customer in customers:
            kwh = usage(customer)
            amount = bill(kwh, TIERS)
            print(f"{customer[0]} | {customer[1]} | {kwh} kWh | {money(amount)}")
    elif sub_choice == "2":
        code = input("Mã khách hàng: ").strip()
        customer = _find_customer_by_code(customers, code)
        if customer is None:
            print(f"Lỗi: Không có khách hàng {code.upper()}")
            return

        kwh = usage(customer)
        if kwh == 0:
            print("Tháng này không dùng điện.")
        else:
            _print_breakdown_lines(breakdown(kwh, TIERS))
    else:
        print("Lựa chọn không hợp lệ.")


def _handle_update_reading(customers):
    """Xử lý chức năng 2: ghi chỉ số mới cho một hộ."""
    code = input("Mã khách hàng: ").strip()
    reading_text = input("Chỉ số mới: ").strip()
    try:
        updated = update_reading(customers, code, reading_text)
        kwh = usage(updated)
        amount = bill(kwh, TIERS)
        print(f"Đã ghi {updated[0]}: {kwh} kWh, {money(amount)}.")
    except ValueError as error:
        print(f"Lỗi: {error}")


def _handle_top_user(customers):
    """Xử lý chức năng 4: hiển thị hộ dùng nhiều điện nhất."""
    best = top_user(customers)
    if best is None:
        print("Chưa có dữ liệu khách hàng.")
        return
    print(f"Dùng nhiều nhất: {best[0]} - {best[1]} ({usage(best)} kWh)")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    customers = make_customers()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            view_menu(customers)
        elif choice == "2":
            _handle_update_reading(customers)
        elif choice == "3":
            total_amount = total_bill(customers, TIERS)
            print(f"Tổng tiền điện cả tổ: {money(total_amount)}")
        elif choice == "4":
            _handle_top_user(customers)
        elif choice == "5":
            print("Đã chốt sổ ghi điện. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()