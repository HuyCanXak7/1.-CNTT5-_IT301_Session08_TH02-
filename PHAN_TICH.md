
# PHÂN TÍCH BÀI 2 - FPT PLAY XEM TIẾP

## 1. Input / Output

### Chức năng 1: Xem danh sách
- Input: Không có.
- Output: Danh sách chương trình và số lượng chương trình.
- Danh sách rỗng: Hiển thị None và số lượng bằng 0.

### Chức năng 2: Mở chương trình
- Input: Tên chương trình.
- Output: Đưa chương trình lên đầu danh sách.
- Nếu chương trình đã tồn tại: Xóa vị trí cũ rồi thêm lên đầu.
- Nếu danh sách vượt quá 5 chương trình: Xóa chương trình cuối.
- Tên trống hoặc dài hơn 40 ký tự: Báo lỗi.

### Chức năng 3: Xem tiếp
- Input: Không có.
- Output: Chương trình ở đầu danh sách.
- Danh sách rỗng: Thông báo danh sách trống.

### Chức năng 4: Đánh dấu đã xem xong
- Input: Tên chương trình.
- Output: Xóa chương trình khỏi danh sách.
- Nếu không tồn tại: Thông báo không tìm thấy.
- Nếu danh sách rỗng: Không làm thay đổi dữ liệu.

### Chức năng 5: Thoát
- Input: Lựa chọn 5.
- Output: Kết thúc chương trình.

## 2. Luồng xử lý

1. Khởi tạo ContinueList với head và tail bằng None.
2. Hiển thị menu.
3. Nhận lựa chọn từ người dùng.
4. Gọi chức năng tương ứng.
5. Kiểm tra dữ liệu đầu vào.
6. Cập nhật danh sách liên kết.
7. Quay lại menu hoặc thoát.

## 3. Sơ đồ head và tail

### Trước khi mở lại chương trình cuối

head
 |
 v
[A] -> [B] -> [C] -> [D] -> None
                  tail

### Sau khi mở lại chương trình D

head
 |
 v
[D] -> [A] -> [B] -> [C] -> None
                  tail

### Khi mở chương trình thứ sáu

head
 |
 v
[F] -> [E] -> [D] -> [C] -> [B] -> None
                              tail

Chương trình A bị xóa vì vượt quá giới hạn 5.

## 4. Bảng trường hợp biên

| Trường hợp | add_first | remove |
|---|---|---|
| Danh sách rỗng | head và tail cùng trỏ node mới | Trả về False |
| Một node | Node mới trở thành head | Xóa node đưa head và tail về None |
| Trúng head | Thêm node mới phía trước | Cập nhật head |
| Trúng tail | Thêm node mới phía trước | Cập nhật tail về node trước |
| Không có | Vẫn thêm node mới | Trả về False |

## 5. Độ phức tạp

- add_first: O(1).
- remove: O(n).
- next_watch: O(1).
- watch: O(n) do phải tìm và xóa chương trình cũ.
- to_text: O(n).

Trong đó n là số chương trình trong danh sách.
