"""Nghiệp vụ hàng đợi thanh toán MoMo.

Hàng đợi chính sử dụng collections.deque.
LinkedQueue được sử dụng để so sánh hiệu năng.
"""

import sys
import time
import re
from collections import deque


class Node:
    """Node của danh sách liên kết đơn."""

    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class LinkedQueue:
    """Hàng đợi liên kết đơn, sử dụng head và tail."""

    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    def enqueue(self, value):
        """Thêm phần tử vào cuối hàng đợi."""

        node = Node(value)

        if self.tail is None:
            self.head = node
        else:
            self.tail.next = node

        self.tail = node
        self._size += 1

    def dequeue(self):
        """Lấy phần tử đầu hàng đợi."""

        if self.head is None:
            raise IndexError("hàng đợi rỗng")

        value = self.head.value
        self.head = self.head.next

        if self.head is None:
            self.tail = None

        self._size -= 1
        return value


class PaymentQueue:
    """Hàng đợi thanh toán sử dụng deque."""

    def __init__(self):
        self.requests = deque()
        self.issued = 0


def money(value):
    """Định dạng tiền Việt Nam."""

    return f"{value:,}".replace(",", ".") + "đ"


def submit(queue, phone_text, amount_text):
    """Kiểm tra dữ liệu và gửi yêu cầu thanh toán."""

    phone = str(phone_text).strip()
    amount_str = str(amount_text).strip()

    # Kiểm tra số điện thoại gồm 10 chữ số, bắt đầu bằng 0.
    if not re.fullmatch(r"0[0-9]{9}", phone):
        raise ValueError("Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0")

    # Kiểm tra số tiền phải là số nguyên viết bằng chữ số.
    if not re.fullmatch(r"[0-9]+", amount_str):
        raise ValueError("Số tiền phải là số nguyên từ 1.000 đến 50.000.000")

    amount = int(amount_str)

    # Kiểm tra giới hạn số tiền.
    if not 1000 <= amount <= 50_000_000:
        raise ValueError("Số tiền phải là số nguyên từ 1.000 đến 50.000.000")

    # Chỉ cấp mã khi dữ liệu đã hợp lệ.
    queue.issued += 1
    request_id = f"YC{queue.issued:05d}"

    request = (request_id, phone, amount)

    # Thêm yêu cầu vào cuối deque.
    queue.requests.append(request)

    return request


def make_queue():
    """Tạo hàng đợi mẫu gồm 4 yêu cầu thanh toán."""

    queue = PaymentQueue()

    sample_requests = [
        ("0901112223", "150000"),
        ("0934556677", "2500000"),
        ("0987001122", "45000"),
        ("0909090909", "800000"),
    ]

    for phone, amount in sample_requests:
        submit(queue, phone, amount)

    return queue


def process(queue, k_text):
    """Xử lý tối đa k yêu cầu đầu hàng đợi bằng popleft()."""

    k_str = str(k_text).strip()

    # Kiểm tra k phải là số nguyên dương.
    if not re.fullmatch(r"[0-9]+", k_str):
        raise ValueError("Số yêu cầu phải là số nguyên dương")

    k = int(k_str)

    if k <= 0:
        raise ValueError("Số yêu cầu phải là số nguyên dương")

    # Kiểm tra hàng đợi rỗng.
    if not queue.requests:
        raise ValueError("Không có yêu cầu đang chờ")

    processed = []

    # Lấy tối đa k phần tử từ đầu deque.
    for _ in range(k):
        if not queue.requests:
            break

        request = queue.requests.popleft()
        processed.append(request)

    return processed


def bench_drain(sizes):
    """Đo thời gian lấy hết phần tử của ba cách cài hàng đợi."""

    results = []

    for n in sizes:

        list_queue = list(range(n))

        linked_queue = LinkedQueue()
        for value in range(n):
            linked_queue.enqueue(value)

        deque_queue = deque(range(n))


        def drain_list():
            while list_queue:
                list_queue.pop(0)

        def drain_linked():
            while linked_queue.head is not None:
                linked_queue.dequeue()

        def drain_deque():
            while deque_queue:
                deque_queue.popleft()

        start = time.perf_counter()
        drain_list()
        list_ms = (time.perf_counter() - start) * 1000

        start = time.perf_counter()
        drain_linked()
        linked_ms = (time.perf_counter() - start) * 1000

        start = time.perf_counter()
        drain_deque()
        deque_ms = (time.perf_counter() - start) * 1000

        results.append((n, list_ms, linked_ms, deque_ms))

    return results


def memory_report(n):
    """Đo bộ nhớ của list và deque chứa n số nguyên."""

    list_data = list(range(n))
    deque_data = deque(range(n))

    # Chỉ đo kích thước cấu trúc, không tính kích thước các số nguyên.
    list_bytes = sys.getsizeof(list_data)
    deque_bytes = sys.getsizeof(deque_data)

    return list_bytes, deque_bytes
