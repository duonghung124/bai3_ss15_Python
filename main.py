
available_seats = 50
flight_revenue = 0.0
BASE_PRICE = 2000.0

def calculate_total_price(quantity, seat_class):
    """
    Tính toán chi phí cho vé máy bay.
    param quantity: int, số lượng vé
    param seat_class: int, hạng vé (1: Economy, 2: Business)
    return: float, tổng tiền sau phí
    """
    price_per_ticket = BASE_PRICE if seat_class == 1 else BASE_PRICE * 1.5
    subtotal = price_per_ticket * quantity
    total = subtotal * 1.05  # Phí dịch vụ 5%
    return total

def book_tickets(quantity, seat_class):
    global available_seats, flight_revenue
    
    if quantity > available_seats:
        print(f"Rất tiếc, chuyến bay chỉ còn {available_seats} chỗ trống.")
        return

    total_price = calculate_total_price(quantity, seat_class)
    available_seats -= quantity
    flight_revenue += total_price
    
    print(f"-> Xác nhận đặt chỗ:\nSố lượng: {quantity} | Hạng: {'Economy' if seat_class == 1 else 'Business'}")
    print(f"Tổng thanh toán: ${total_price:.1f}\nĐặt vé thành công! Ghế trống còn lại: {available_seats}")

def cancel_tickets(quantity):
    global available_seats, flight_revenue
    
    if available_seats + quantity > 50:
        print("Lỗi: Số lượng vé hủy vượt quá số vé đã bán ra.")
        return
    
    refund_per_ticket = BASE_PRICE * 0.8
    total_refund = refund_per_ticket * quantity
    
    available_seats += quantity
    flight_revenue -= total_refund
    print(f"Hủy vé thành công. Hệ thống đã hoàn lại: ${total_refund:.1f} (80% giá cơ bản).")
    print(f"Ghế trống hiện tại: {available_seats}")

def show_flight_status():
    """
    In ra báo cáo tình trạng chuyến bay hiện tại.
    """
    print(f"--- TÌNH TRẠNG CHUYẾN BAY VN2026 ---")
    print(f"Sức chứa tối đa: 50")
    print(f"Ghế đã đặt: {50 - available_seats}")
    print(f"Ghế trống: {available_seats}")
    print(f"Tổng doanh thu hiện tại: ${flight_revenue:.1f}")

def main():
    while True:
        print("\n============= SKYBOOKING SYSTEM =============")
        print("Chuyến bay: VN2026 | Khởi hành: Hà Nội")
        print("1. Đặt vé máy bay\n2. Hủy vé & Hoàn tiền\n3. Xem tình trạng chuyến bay\n4. Đóng hệ thống")
        choice = input("Chọn chức năng (1-4): ")

        if choice == '1':
            qty = int(input("Nhập số lượng vé: "))
            cls = int(input("Chọn hạng vé (1: Economy, 2: Business): "))
            if qty > 0 and cls in [1, 2]:
                book_tickets(qty, cls)
            else:
                print("Dữ liệu không hợp lệ!")
        elif choice == '2':
            qty = int(input("Nhập số lượng vé muốn hủy: "))
            if qty > 0:
                cancel_tickets(qty)
        elif choice == '3':
            show_flight_status()
        elif choice == '4':
            print("Kết thúc phiên làm việc. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ.")

if __name__ == "__main__":
    main()