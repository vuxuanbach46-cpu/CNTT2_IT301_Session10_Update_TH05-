"""
Chương trình menu quản lý hàng đợi thanh toán MoMo.

Chạy chương trình:
python main.py
"""

from thanh_toan import (
    make_queue,
    money,
    submit,
    process,
    bench_drain,
    memory_report,
)

# Các kích thước dùng để đo hiệu năng.
SIZES = (20000, 40000, 80000)


def show_menu():
    """Hiển thị menu chính."""

    print()
    print("===== MOMO - HÀNG ĐỢI THANH TOÁN =====")
    print("1. Xem hàng đợi")
    print("2. Gửi yêu cầu")
    print("3. Xử lý yêu cầu")
    print("4. Đo ba cách cài hàng đợi")
    print("5. Thoát")


def show_queue(queue):
    """Hiển thị toàn bộ yêu cầu đang chờ."""

    # Duyệt deque mà không lấy phần tử ra.
    for request in queue.requests:
        request_id, phone, amount = request

        print(f"{request_id} | {phone} | {money(amount)}")

    print(f"Đang chờ: {len(queue.requests)} yêu cầu")


def send_request(queue):
    """Nhập thông tin và gửi yêu cầu thanh toán."""

    phone = input("Số điện thoại: ")
    amount = input("Số tiền: ")

    # Kiểm tra và thêm yêu cầu bằng hàm nghiệp vụ.
    request = submit(queue, phone, amount)

    request_id, _, amount_value = request

    print(f"Đã nhận {request_id}: {money(amount_value)}.")


def process_requests(queue):
    """Nhập số lượng yêu cầu cần xử lý."""

    k = input("Số yêu cầu cần xử lý: ")

    # Gọi hàm nghiệp vụ xử lý hàng đợi.
    processed = process(queue, k)

    # Hiển thị lần lượt các yêu cầu đã xử lý.
    for request in processed:
        request_id, phone, amount = request

        print(f"Đã xử lý {request_id}: {money(amount)}")


def show_benchmark():
    """Đo và hiển thị hiệu năng ba cách cài hàng đợi."""

    results = bench_drain(SIZES)

    print()
    print("n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)")

    for n, list_ms, linked_ms, deque_ms in results:
        print(f"{n} | {list_ms:.1f} | " f"{linked_ms:.1f} | {deque_ms:.1f}")

    # Đo bộ nhớ của list và deque chứa 80.000 phần tử.
    list_bytes, deque_bytes = memory_report(80000)

    print(f"80000 phần tử: list {list_bytes} byte, " f"deque {deque_bytes} byte")


def main():
    """Vòng lặp điều khiển chương trình."""

    # Khởi tạo hàng đợi mẫu gồm 4 yêu cầu.
    queue = make_queue()

    while True:
        show_menu()

        try:
            choice = input("Chọn chức năng (1-5): ").strip()

            if choice == "1":
                show_queue(queue)

            elif choice == "2":
                try:
                    send_request(queue)
                except ValueError as error:
                    print(f"Lỗi: {error}")

            elif choice == "3":
                try:
                    process_requests(queue)
                except ValueError as error:
                    print(f"Lỗi: {error}")

            elif choice == "4":
                show_benchmark()

            elif choice == "5":
                print("MoMo cảm ơn bạn!")
                break

            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")

        except (KeyboardInterrupt, EOFError):
            print("\nMoMo cảm ơn bạn!")
            break


if __name__ == "__main__":
    main()
