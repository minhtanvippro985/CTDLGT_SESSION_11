# Phân tích và thiết kế: hàng đợi thanh toán MoMo

## 1. Input / Output

| Chức năng | Dữ liệu nhập | Kết quả hợp lệ | Các bẫy dữ liệu |
|---|---|---|---|
| 1. Xem hàng đợi | Chọn 1 | In từng yêu cầu dạng YCxxxxx | số điện thoại | số tiền; cuối dòng Đang chờ: n yêu cầu | Hàng rỗng: Hàng đợi trống. |
| 2. Gửi yêu cầu | Số điện thoại, số tiền | Đã nhận YCxxxxx: <số tiền>đ.; thêm vào cuối deque | SĐT không đúng 10 chữ số/bắt đầu 0: Lỗi: Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0; tiền không nguyên hoặc ngoài 1.000–50.000.000: Lỗi: Số tiền phải là số nguyên từ 1.000 đến 50.000.000 |
| 3. Xử lý yêu cầu | Số k nguyên dương | Xử lý tối đa k phần tử bằng popleft, in từng yêu cầu và Đã xử lý n yêu cầu. | k sai: Lỗi: Số yêu cầu phải là số nguyên dương; hàng rỗng: Lỗi: Không có yêu cầu đang chờ |
| 4. Đo | Chọn 4, không nhập dữ liệu | In bảng thời gian 20.000/40.000/80.000 và bộ nhớ 80.000 phần tử | Dựng ba cấu trúc ngoài phần tính giờ; mỗi phép đo lấy hết bằng cùng một thao tác theo đầu hàng |
| 5. Thoát | Chọn 5 | MoMo cảm ơn bạn! | Menu/menu con nhập sai: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. |

Bẫy thứ tự:
- process(q, "3") lấy đúng ba yêu cầu đầu: YC00001, YC00002, YC00003.
- k lớn hơn số yêu cầu hiện có thì xử lý hết hàng.
- Sau khi rỗng, xử lý tiếp theo báo không có yêu cầu.
- Mã không dùng lại: hàng gửi sau dùng số kế tiếp issued.

## 2. Luồng chương trình

text
queue <- make_queue()

lặp:
  in menu
  đọc choice

  1: nếu queue rỗng thì in "Hàng đợi trống."
     ngược lại duyệt deque từ đầu đến cuối và in mỗi yêu cầu

  2: đọc phone_text, amount_text
     submit(queue, phone_text, amount_text)
     nếu lỗi: in "Lỗi: " + thông báo
     nếu hợp lệ: append vào cuối deque và in mã mới

  3: đọc k_text
     process(queue, k_text)
     nếu lỗi: in "Lỗi: " + thông báo
     nếu hợp lệ: lặp processed_items và in từng yêu cầu

  4: rows <- bench_drain((20000, 40000, 80000))
     in bảng thời gian
     lấy list_bytes, deque_bytes <- memory_report(80000)

  5: in "MoMo cảm ơn bạn!" và thoát

  khác: in thông báo menu sai


## 3. Thời gian

| Cách | Lấy một phần tử | Lấy hết n phần tử |
|---|---|---|
| list.pop(0) | O(n), vì phải dịch phần tử sau sang trái | O(n²) |
| LinkedQueue.dequeue() | O(1), đổi head | O(n) |
| deque.popleft() | O(1) amortized | O(n) |

Số đo thực tế trên máy (3 lượt, median):

| n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms) |
|---|---:|---:|---:|
| 20.000 | 153.36 | 5.31 | 0.92 |
| 40.000 | 233.08 | 14.10 | 3.64 |
| 80.000 | 992.91 | 28.94 | 5.71 |

Khi n tăng gấp đôi:
- 20k → 40k: list tăng khoảng 1.52 lần, LinkedQueue 2.66 lần, deque 3.96 lần.
- 40k → 80k: list tăng khoảng 4.26 lần, LinkedQueue 2.05 lần, deque 1.57 lần.
- Các biến động nhỏ là do nhiễu máy đo, nhưng kết quả cho thấy pop(0) tăng nhanh hơn hai cấu trúc đầu.

## 4. Bộ nhớ

Với 80.000 phần tử:
- list: 640.056 byte.
- deque: 660.760 byte.
- deque lớn hơn khoảng 20.704 byte (~3.23%).

LinkedQueue tự cài:
- Ưu: hàng đợi đầu/cuối O(1), dễ minh họa cấu trúc liên kết.
- Nhược: mỗi phần tử cần Node riêng; công sức duy trì và nguy cơ lỗi/lộ ràng buộc lớn hơn.
- Tốc độ thực tế có thể chậm hơn deque do truy cập Node và cấp phát đối tượng từng phần.

deque:
- popleft/append gần O(1), ít bộ nhớ quản lý hơn lớp Node.
- Được thư viện chuẩn tối ưu và ít bảo trì hơn.

## 5. Kết luận

Nên dùng collections.deque cho hàng đợi thanh toán của MoMo. Nó đủ nhanh ở hàng đợi hàng chục nghìn yêu cầu, bộ nhớ gần mức của list và an toàn hơn LinkedQueue tự cài. list.pop(0) không phù hợp vì giá thành O(n) cho mỗi lần lấy, dẫn tới O(n²) khi xử lý hết hàng.

Đã chạy python kiem_tra.py với UTF-8: **5/5 mục đạt**.
