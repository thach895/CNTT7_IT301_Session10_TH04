# Phân tích và thiết kế: Quay lại, Tiến tới VnExpress

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem bài đang đọc | Không có | `Đang đọc: <mã bài>` | Không có |
| 2. Mở bài | Mã bài (chuỗi; chấp nhận chữ thường và khoảng trắng đầu/cuối) | Chuẩn hóa mã, đưa bài đang đọc vào `back`, xóa `forward`, mở mã mới | Mã sai: `Lỗi: Mã bài phải có dạng A và 3 chữ số`; trùng bài hiện tại: `Lỗi: Bạn đang đọc bài <mã>` |
| 3. Quay lại | Không có | Mở bài gần nhất trong `back`, đưa bài vừa rời vào `forward` | `Lỗi: Không có bài để quay lại` |
| 4. Tiến tới | Không có | Mở bài ở đỉnh `forward`, đưa bài vừa rời vào `back` | `Lỗi: Không có bài để tiến tới` |
| 5. Xem lịch sử | Menu phụ: `1` xem quay lại, `2` xem tiến tới, `3` về menu chính | In danh sách theo thứ tự có thể truy cập, bài sẽ tới trước đứng trước | Danh sách rỗng: `(trống)`; menu phụ sai: `Lựa chọn không hợp lệ.` |
| 6. Thoát | Không có | In `Cảm ơn bạn đã đọc VnExpress!` và kết thúc | Menu chính sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.` |

## 2. Luồng chương trình

1. Khởi tạo `Reader` ở `A100`; `back` là `deque(maxlen=5)`, `forward` là list.
2. In menu chính. Xem bài hiện tại chỉ đọc `current`.
3. Khi mở bài, `check_code` chuẩn hóa và xác thực mã. Nếu mã giống `current`, báo lỗi và giữ nguyên trạng thái. Nếu khác, append `current` vào `back` (tự bỏ bài cũ nhất nếu đủ 5), xóa `forward`, rồi cập nhật `current`.
4. Quay lại: nếu `back` rỗng thì báo lỗi; nếu có, đưa `current` vào cuối `forward`, rồi lấy bài ở cuối `back` làm `current`.
5. Tiến tới: nếu `forward` rỗng thì báo lỗi; nếu có, đưa `current` vào `back`, rồi pop bài ở cuối `forward` làm `current`.
6. Xem lịch sử ở menu phụ: tạo bản sao theo thứ tự truy cập kế tiếp, in `(trống)` nếu rỗng; không thay đổi hai cấu trúc. Lựa chọn lỗi chỉ báo lỗi và hỏi lại.
7. Mỗi lỗi thao tác được in ra, sau đó menu tiếp tục; lựa chọn 6 kết thúc chương trình.

Mã giả:

```text
mở(mã):
    mã = kiểm tra_và_chuẩn_hóa(mã)
    nếu mã == current: báo lỗi
    back.append(current)       # nếu đầy, deque tự bỏ đầu cũ nhất
    xóa hết forward
    current = mã

quay_lại:
    nếu back rỗng: báo lỗi
    forward.append(current)
    current = back.pop()

tiến_tới:
    nếu forward rỗng: báo lỗi
    back.append(current)
    current = forward.pop()
```

## 3. Trạng thái sau từng thao tác

| Thao tác | current | back (cũ -> mới) | forward (đáy -> đỉnh) |
|---|---|---|---|
| Bắt đầu | A100 | `[]` | `[]` |
| Quay lại (lỗi vì rỗng) | A100 | `[]` | `[]` |
| Mở `a201` | A201 | `[A100]` | `[]` |
| Mở `A202` | A202 | `[A100, A201]` | `[]` |
| Mở lại `A202` (lỗi, trạng thái không đổi) | A202 | `[A100, A201]` | `[]` |

## 4. deque(maxlen) và Big-O

Khi `back` đã có 5 phần tử, `back.append(current)` tự động loại phần tử đầu (bài cũ nhất) và giữ phần tử vừa thêm ở cuối. Không cần tự tìm/xóa chỉ số nên tránh cắt nhầm bài; bộ nhớ lịch sử quay lại luôn tối đa 5 bài.

Xóa phần tử đầu list có chi phí O(n), vì các phần tử sau phải dịch vị trí. Tự quản lý giới hạn bằng list cũng dễ sai chỉ số và có thể vô tình xóa phần tử vừa thêm thay vì phần tử cũ nhất.

| Thao tác | Cấu trúc | Độ phức tạp |
|---|---|---|
| Append/pop ở hai đầu lịch sử quay lại | `deque` | O(1) |
| Thêm/lấy bài trên đỉnh tiến tới | `list.append` / `list.pop()` | O(1) khấu hao |
| Xem lịch sử | Sao chép/đảo thứ tự tối đa 5 phần tử của `back`, hoặc `n` phần tử của `forward` | O(5) cho back; O(n) cho forward |
| Xóa đầu list thủ công khi đầy | `list.pop(0)` | O(n) |
