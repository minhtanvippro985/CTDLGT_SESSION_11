# Phân tích và thiết kế: mẫu in Sapo

## 1. Input / Output

| Chức năng         | Dữ liệu nhập (kiểu)                                 | Kết quả in ra khi hợp lệ                                                                        | Thông báo trong các bẫy                                                                                                              |
| ------------------- | ------------------------------------------------------- | --------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------- |
| 1. Xem các mẫu in | Chọn 1 (chuỗi từ menu chính)                        | In danh sách theo số thứ tự, mỗi mẫu một dòng                                               | Không có dữ liệu: vẫn in số thứ tự nếu danh sách có mẫu; menu chính sai nhập được xử lý ở mục 4                     |
| 2. Thêm mẫu in    | Một chuỗi mẫu in; loại bỏ khoảng trắng hai đầu | Đã thêm mẫu <số_mẫu_mới>. và không in mẫu nếu thành công                               | Rỗng hoặc hơn 200 ký tự: Lỗi: Mẫu in phải có từ 1 đến 200 ký tự; ngoặc sai: Lỗi: <thông báo check_template>            |
| 3. Kiểm tra mẫu   | Chọn 1 hoặc 2, sau đó nhập chuỗi mẫu             | Chế độ 1: Hợp lệ hoặc Không hợp lệ; chế độ 2: Hợp lệ hoặc thông báo lỗi chi tiết | Mẫu rỗng/dài: Lỗi: Mẫu in phải có từ 1 đến 200 ký tự; menu phụ không phải 1/2: Lựa chọn cách kiểm tra không hợp lệ |
| 4. Thoát           | Chọn 4                                                 | Đã lưu các mẫu in. Tạm biệt!                                                                 | Chọn khác 1-4: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.                                                          |

Các thông báo lỗi chi tiết:

- Đóng không có mở: Vị trí : dấu '<c></c>' không có dấu mở
- Đóng không khớp: Vị trí : dấu '<c></c>' không khớp với '<o></o>' ở vị trí <q></q>
- Nháy kép chưa đóng: Vị trí <q></q>: dấu nháy kép chưa được đóng
- Mở chưa đóng: Vị trí <q></q>: dấu '<o></o>' chưa được đóng

Các bẫy nghiệp vụ:

| Dữ liệu                                | Kết quả mong đợi                                                                        |
| ---------------------------------------- | ------------------------------------------------------------------------------------------- |
| ([)]                                     | Không hợp lệ; lỗi đầu tiên tại vị trí 3: dấu ) không khớp với [ ở vị trí 2 |
| "{" "}"                                  | Hợp lệ, ngoặc trong vùng nháy kép không được xét                                 |
| a)(                                      | Lỗi vị trí 2, không báo ngoặc ( ở cuối                                              |
| {[(                                      | Ngoặc mở gần cuối nhất, vị trí 3 chưa được đóng                                |
| Giảm (10%]                              | Lỗi vị trí 10: dấu ] không khớp với ( ở vị trí 6                                  |
| Lời cảm ơn "hẹn gặp lại            | Lỗi vị trí 12: dấu nháy kép chưa được đóng                                      |
| Chuỗi rỗng hoặc có trên 200 ký tự | Mẫu in phải có từ 1 đến 200 ký tự                                                   |

## 2. Luồng chương trình

### Mã giả tổng quát

text
templates <- make_templates()

LẶP_LẠI:
  in menu chính
  đọc lựa_chọn

  NẾU 1:
    lặp chỉ mục i, mẫu trong templates:
      in i + ". " + mẫu

  NẾU 2:
    đọc raw_template
    clean(raw_template)                  // kiểm tra rỗng và độ dài
    check_template(raw_template)         // kiểm tra ngoặc
    nếu hợp lệ: append vào templates
    nếu lỗi: in "Lỗi: " + thông báo

  NẾU 3:
    in menu con
    đọc chế_độ
    nếu chế_độ không phải "1" hoặc "2":
      in "Lựa chọn cách kiểm tra không hợp lệ"
      tiếp_tục
    đọc raw_template
    clean(raw_template)
    error <- check_template(raw_template)
    nếu chế_độ = "1":
      in "Hợp lệ" nếu error = None, ngược lại "Không hợp lệ"
    nếu chế_độ = "2":
      in "Hợp lệ" nếu error = None, ngược lại error

  NẾU 4:
    in "Đã lưu các mẫu in. Tạm biệt!"
    thoát vòng lặp

  CHỌN_KHÁC:
    in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4."

NẾU luồng nhập kết thúc (EOF):
  thoát vòng lặp

### Luồng check_template(text)

text
cleaned_text <- bỏ khoảng trắng hai đầu và kiểm tra 1..200 ký tự
stack <- LinkedStack rỗng
in_quote <- False
quote_pos <- None

với mỗi ký_tự ch ở vị trí pos từ 1:
  nếu ch là nháy kép:
    nếu chưa trong nháy: bật trạng thái và ghi pos
    ngược lại: tắt trạng thái và xóa quote_pos
  ngược lại nếu đang trong nháy:
    bỏ qua ch
  ngược lại nếu ch là mở "(", "[", "{":
    push(ch, pos)
  ngược lại nếu ch là đóng ")", "]", "}":
    nếu stack rỗng: báo đóng không có dấu mở
    lấy (open_ch, open_pos) ở đỉnh
    nếu open_ch không phải cặp của ch:
      báo không khớp
    ngược lại: pop

hết chuỗi:
  nếu còn trong nháy: báo nháy kép ở vị trí mở
  nếu stack còn phần tử: pop một phần tử từ đỉnh;
    phần tử đó là ngoặc mở gần cuối nhất
  ngược lại: hợp lệ

## 3. Chạy tay check_template

| Mẫu        | Ký tự (vị trí)                              | Ngăn xếp (đáy -> đỉnh) | Kết luận                                                                                                             |
| ----------- | ----------------------------------------------- | ---------------------------- | ---------------------------------------------------------------------------------------------------------------------- |
| Giảm (10%] | Các ký tự ở vị trí 1-5                    | []                           | Stack rỗng; các ký tự thường không làm thay đổi stack                                                        |
| Giảm (10%] | ( vị trí 6                                    | [('(', 6)]                   | Push ngoặc mở (                                                                                                      |
| Giảm (10%] | 1 vị trí 7, 0 vị trí 8, % vị trí 9        | [('(', 6)]                   | Ký tự thường không làm thay đổi stack                                                                          |
| Giảm (10%] | ] vị trí 10                                   | [('(', 6)]                   | Dấu ] không khớp; kết quả: Vị trí 10: dấu ']' không khớp với '(' ở vị trí 6                              |
| ([)]        | ( vị trí 1                                    | (                            | Push ngoặc mở                                                                                                        |
| ([)]        | [ vị trí 2                                    | (, [                         | Push ngoặc mở; đỉnh là [                                                                                          |
| ([)]        | ) vị trí 3                                    | (, [                         | Đóng ) không khớp với đỉnh [ ở vị trí 2; kết quả: Vị trí 3: dấu ')' không khớp với '[' ở vị trí 2 |
| ([)]        | Các ký tự sau vị trí 3 không được xét | -                            | Trả lỗi đầu tiên rồi dừng                                                                                       |

Ghi chú về trình bày bảng: (<vị_trí>) có nghĩa là Node lưu cặp (ký_tự, vị_trí). Ví dụ ngăn xếp sau khi đọc ( là [('(', 6)], đáy -> đỉnh.

## 4. Big-O, bộ nhớ

Chỉ đếm số ngoặc mở và đóng là không đủ vì các ngoặc còn cần phải có thứ tự đóng đúng cặp. Ví dụ ([)] có một ngoặc mở (, một ngoặc mở [, và một ngoặc đóng ); nếu chỉ giữ số đếm tổng hoặc hai biến đếm, mẫu có thể bị coi hợp lệ sai. Ngăn xếp lưu:

- loại ngoặc ở đỉnh để kiểm tra cặp: ( ghép ), [ ghép ], { ghép };
- vị trí mở để in được vị trí trong thông báo;
- thứ tự lồng nhau để phát hiện ngoặc đóng không khớp.

Ngoài ra, khi kết thúc chuỗi cần biết ngoặc mở nào chưa đóng; ngăn xếp cho phép lấy ngay ngoặc mở gần cuối cùng nhất (ở đỉnh).

check_template duyệt mẫu đúng một lần. Mỗi thao tác push, pop, peek, is_empty, size là O(1), nên:

- Thời gian: **O(n)**, với n là độ dài chuỗi đã bỏ khoảng trắng hai đầu.
- Bộ nhớ ngăn xếp: **O(n)** trong trường hợp xấu nhất.
- Ngăn xếp có nhiều phần tử nhất khi chuỗi gồm các ngoặc mở lồng nhau bên ngoài nháy kép, ví dụ "[{({{..."; nháy kép mở hoặc chuỗi ký tự thường không làm ngăn xếp tăng. Ký tự ngoặc trong "..." hoàn toàn bị bỏ qua.

Do yêu cầu giới hạn mẫu tối đa 200 ký tự, kích thước ngăn xếp thực tế tối đa 200 Node, nên cũng có thể xem giới hạn bộ nhớ cứng là O(200) = O(1) theo yêu cầu kích thước đầu vào đã bị chặn. Tuy nhiên theo độ dài mẫu n, biểu thức chuẩn vẫn là O(n).

## 5. Xác nhận bằng bộ kiểm tra


powershell
$env:PYTHONIOENCODING='utf-8'
python kiem_tra.py
