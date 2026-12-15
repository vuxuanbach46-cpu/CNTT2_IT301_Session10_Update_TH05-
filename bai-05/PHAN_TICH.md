# Phân tích và thiết kế: hàng đợi thanh toán MoMo

## 1. Input / Output

| Chức năng               | Dữ liệu nhập (kiểu)                    | Kết quả khi hợp lệ                                                 | Thông báo trong các bẫy                                                            |
| ----------------------- | -------------------------------------- | ------------------------------------------------------------------ | ---------------------------------------------------------------------------------- |
| Xem hàng chờ            | Không có                               | Hiển thị danh sách yêu cầu thanh toán đang chờ, theo thứ tự FIFO.  | `Không có yêu cầu đang chờ` nếu hàng đợi rỗng.                                     |
| Thêm yêu cầu thanh toán | Số điện thoại (`str`), số tiền (`int`) | Thêm yêu cầu thanh toán vào cuối hàng đợi.                         | `Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0` nếu số điện thoại không hợp lệ. |
| Kiểm tra số tiền        | Số tiền (`int`)                        | Chấp nhận số tiền từ 1.000 đến 50.000.000.                         | `Số tiền phải là số nguyên từ 1.000 đến 50.000.000` nếu số tiền không hợp lệ.      |
| Xử lý thanh toán        | Số yêu cầu cần xử lý (`int`)           | Lấy và xử lý lần lượt k yêu cầu đầu hàng đợi theo FIFO.            | `Không có yêu cầu đang chờ` nếu hàng đợi rỗng.                                     |
| Đo hiệu năng            | n = 20.000, 40.000, 80.000             | In bảng so sánh thời gian thực thi của List, LinkedQueue và Deque. | Không có lỗi dữ liệu nếu sử dụng các giá trị n hợp lệ.                             |
| Thoát                   | Lựa chọn menu (`int`)                  | Kết thúc chương trình.                                             | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` nếu chọn sai.                |

### Các trường hợp cần kiểm tra

- Số điện thoại phải có đúng 10 ký tự, tất cả đều là chữ số và bắt đầu bằng `0`.
- Số tiền phải là số nguyên trong khoảng từ 1.000 đến 50.000.000.
- Không chấp nhận số tiền là số thực, chuỗi hoặc số nằm ngoài giới hạn.
- Số yêu cầu cần xử lý phải là số nguyên dương.
- Nếu số yêu cầu cần xử lý lớn hơn số phần tử hiện có, chỉ xử lý số yêu cầu đang có.
- Nếu hàng đợi rỗng, không thực hiện thao tác lấy phần tử.
- Nếu nhập sai menu, chương trình thông báo lỗi và tiếp tục hiển thị menu.

## 2. Luồng chương trình

### 2.1. Luồng hoạt động tổng quát

1. Khởi tạo hàng đợi thanh toán.
2. Khởi tạo dữ liệu mẫu gồm 4 yêu cầu thanh toán.
3. Hiển thị menu chính.
4. Người dùng lựa chọn chức năng.
5. Thực hiện chức năng tương ứng.
6. Quay lại menu sau khi hoàn thành hoặc xảy ra lỗi.
7. Chỉ kết thúc khi người dùng chọn chức năng thoát.

### 2.2. Mã giả

```text
BẮT ĐẦU

    Khởi tạo hàng đợi

    Thêm 4 yêu cầu thanh toán mẫu

    LẶP:
        Hiển thị menu

        Nhập lựa chọn

        NẾU lựa chọn = 1:
            Hiển thị các yêu cầu đang chờ
            Nếu hàng đợi rỗng:
                Thông báo không có yêu cầu

        NẾU lựa chọn = 2:
            Nhập số điện thoại
            Kiểm tra số điện thoại

            Nhập số tiền
            Kiểm tra số tiền

            Nếu dữ liệu hợp lệ:
                Thêm yêu cầu vào cuối hàng đợi

        NẾU lựa chọn = 3:
            Nhập số yêu cầu cần xử lý

            Kiểm tra số lượng

            Nếu hàng đợi không rỗng:
                Lấy lần lượt các yêu cầu đầu hàng
                Xử lý theo FIFO

        NẾU lựa chọn = 4:
            Đo thời gian thực thi của:
                List
                LinkedQueue
                Deque

            In bảng kết quả

        NẾU lựa chọn = 5:
            Thông báo thoát
            DỪNG VÒNG LẶP

        NGƯỢC LẠI:
            Thông báo lựa chọn không hợp lệ

KẾT THÚC
```

### 2.3. Nguyên tắc xử lý hàng đợi

Hàng đợi sử dụng nguyên tắc FIFO (First In, First Out).

- Yêu cầu được thêm trước sẽ được xử lý trước.
- Yêu cầu mới được thêm vào cuối hàng.
- Yêu cầu được xử lý sẽ lấy từ đầu hàng.
- Không được thay đổi thứ tự các yêu cầu thanh toán.

Ví dụ:

```text
Ban đầu:       A → B → C → D

Thêm E:        A → B → C → D → E

Xử lý 2:       C → D → E

Thêm F:        C → D → E → F
```

## 3. Thời gian

### 3.1. Phân tích độ phức tạp Big-O

| Cách          | Lấy một phần tử (Big-O) | Lấy hết n phần tử (Big-O) |
| ------------- | ----------------------- | ------------------------- |
| list.pop(0)   | O(n)                    | O(n²)                     |
| LinkedQueue   | O(1)                    | O(n)                      |
| deque.popleft | O(1)                    | O(n)                      |

**Giải thích:**

**1. List – `list.pop(0)`**

- Khi lấy phần tử đầu tiên, Python phải dịch chuyển toàn bộ phần tử phía sau sang trái một vị trí.
- Nếu hàng đợi có n phần tử thì một lần lấy có độ phức tạp O(n).
- Lấy hết n phần tử có tổng độ phức tạp O(n²).

**2. LinkedQueue – Danh sách liên kết**

- Mỗi Node lưu dữ liệu và con trỏ đến Node tiếp theo.
- Sử dụng hai con trỏ `front` và `rear`.
- Khi lấy phần tử, chỉ cập nhật `front` sang Node tiếp theo.
- Không cần dịch chuyển các phần tử.
- Một lần lấy có độ phức tạp O(1).
- Lấy hết n phần tử có độ phức tạp O(n).

**3. Deque – Double-ended Queue**

- Sử dụng `collections.deque`.
- Hàm `popleft()` lấy phần tử đầu hàng trong O(1).
- Không cần dịch chuyển toàn bộ phần tử.
- Lấy hết n phần tử có độ phức tạp O(n).

### 3.2. Bảng benchmark

Môi trường đo:

- Python phiên bản: Python 3.x (ghi phiên bản thực tế).
- Hệ điều hành: Windows 11.
- CPU: Ghi model CPU thực tế.
- RAM: Ghi dung lượng RAM thực tế.

| n      | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms) |
| ------ | ---------------: | ---------------: | ---------: |
| 20.000 |          Chưa đo |          Chưa đo |    Chưa đo |
| 40.000 |          Chưa đo |          Chưa đo |    Chưa đo |
| 80.000 |          Chưa đo |          Chưa đo |    Chưa đo |

**Nhận xét dự kiến:**

- List có thời gian tăng nhanh khi số lượng yêu cầu tăng do phải dịch chuyển phần tử sau mỗi lần lấy.
- LinkedQueue có thời gian tăng gần tuyến tính vì mỗi lần lấy chỉ cập nhật con trỏ.
- Deque cũng có thời gian tăng gần tuyến tính và thường có tốc độ thực thi tốt nhờ được tối ưu trong thư viện chuẩn Python.

Cần sử dụng cùng một bộ dữ liệu, cùng số lượng phần tử và cùng phương pháp đo để đảm bảo kết quả so sánh công bằng.

## 4. Bộ nhớ

### 4.1. List

- Lưu trữ các phần tử trong một vùng mảng động.
- Có thể tự động mở rộng khi thêm phần tử.
- Không cần tạo Node riêng cho từng phần tử.
- Tuy nhiên, thao tác lấy đầu hàng phải dịch chuyển phần tử.

### 4.2. LinkedQueue

- Mỗi phần tử được lưu trong một Node riêng.
- Mỗi Node chứa dữ liệu và con trỏ `next`.
- Cần thêm bộ nhớ để lưu con trỏ của từng Node.
- Có hai con trỏ quản lý đầu và cuối hàng đợi.
- Không cần cấp phát trước một vùng lưu trữ cố định.

### 4.3. Deque

- Sử dụng cấu trúc dữ liệu được Python tối ưu.
- Có thể thêm và lấy phần tử ở hai đầu.
- Không phải dịch chuyển toàn bộ phần tử khi lấy đầu hàng.
- Bộ nhớ được quản lý tự động và có thể mở rộng khi cần.

### 4.4. So sánh bộ nhớ

| Tiêu chí                        | List            | LinkedQueue                    | Deque                      |
| ------------------------------- | --------------- | ------------------------------ | -------------------------- |
| Cách lưu trữ                    | Mảng động       | Các Node liên kết              | Các khối bộ nhớ liên kết   |
| Bộ nhớ phụ                      | Thấp            | Cao hơn do mỗi Node có con trỏ | Có bộ nhớ quản lý các khối |
| Cấp phát                        | Tự động mở rộng | Cấp phát Node khi thêm         | Tự động quản lý            |
| Dịch chuyển phần tử khi lấy đầu | Có              | Không                          | Không                      |
| Quản lý bộ nhớ                  | Đơn giản        | Phải quản lý Node              | Thư viện Python quản lý    |

**Lưu ý khi đo bộ nhớ:**

Có thể sử dụng `sys.getsizeof()` để đo dung lượng bộ nhớ của các cấu trúc dữ liệu.

Tuy nhiên, `sys.getsizeof()` chỉ đo dung lượng trực tiếp của đối tượng, không tính đầy đủ các đối tượng được tham chiếu bên trong.

Đặc biệt với LinkedQueue, cần tính thêm dung lượng của từng Node nếu muốn so sánh tổng bộ nhớ thực tế.

## 5. Kết luận

### 5.1. Bảng đánh giá tổng hợp

| Tiêu chí             | List                                | LinkedQueue                              | Deque             |
| -------------------- | ----------------------------------- | ---------------------------------------- | ----------------- |
| Tốc độ lấy đầu hàng  | Chậm khi dữ liệu lớn                | Nhanh                                    | Nhanh             |
| Bộ nhớ               | Tiết kiệm                           | Tốn thêm bộ nhớ cho Node                 | Quản lý theo khối |
| Độ dễ đọc            | Dễ                                  | Trung bình                               | Dễ                |
| Khả năng bảo trì     | Dễ nhưng không tối ưu cho Queue lớn | Cần quản lý con trỏ                      | Dễ sử dụng        |
| Phù hợp với bài toán | Dữ liệu nhỏ                         | Học cấu trúc dữ liệu và tự cài đặt Queue | Ứng dụng thực tế  |

### 5.2. Lựa chọn giải pháp

Đối với bài toán hàng đợi thanh toán MoMo, nên lựa chọn **Deque (`collections.deque`)** nếu mục tiêu là triển khai một hệ thống xử lý thanh toán thực tế bằng Python.

Lý do:

- Thao tác thêm và lấy phần tử ở hai đầu đều có độ phức tạp O(1).
- Không phải dịch chuyển phần tử như `list.pop(0)`.
- Dễ sử dụng, dễ đọc và dễ bảo trì.
- Được tối ưu trong thư viện chuẩn Python.

LinkedQueue cũng là một giải pháp tốt nếu mục tiêu là tự xây dựng cấu trúc dữ liệu Queue và hiểu rõ cơ chế hoạt động của hàng đợi.

**Kết luận cuối cùng:** Cả LinkedQueue và Deque đều giải quyết được vấn đề hiệu năng của List khi xử lý số lượng lớn yêu cầu thanh toán. Tuy nhiên, Deque phù hợp hơn với ứng dụng Python thực tế, còn LinkedQueue phù hợp hơn với mục tiêu học tập và thực hành cấu trúc dữ liệu.
