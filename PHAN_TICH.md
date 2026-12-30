# Phân tích và thiết kế: ghép sách dùng hết phiếu quà tặng Fahasa

> **Bản demo giảng dạy / lời giải tham khảo.** Tài liệu này được tạo để người hướng dẫn trình diễn thuật toán. Đề gốc quy định AI-0, vì vậy không dùng bản này làm bài nộp tự thực hiện của học viên.

## 1. Input / Output

| Chức năng | Input | Output khi hợp lệ | Trường hợp biên / lỗi |
|---|---|---|---|
| Xem sách | Không | Danh sách theo thứ tự kho và tổng số cuốn | Kho rỗng vẫn in tổng 0 |
| Tìm một phiếu | Chuỗi số tiền | Một cặp sách hoặc thông báo không có cặp | Sai định dạng / ngoài 1.000..5.000.000: báo lỗi |
| Tìm nhiều phiếu | Các số tiền ngăn cách bằng dấu ; | Kết quả theo thứ tự phiếu nhập | Bỏ qua mục rỗng; danh sách toàn mục rỗng báo lỗi; phiếu sai báo đúng thứ tự |
| Thêm sách | Mã, tên, giá | Thêm sách vào cuối kho | Mã sai/trùng, tên rỗng/quá dài, giá sai: không thay đổi kho |
| Thoát | Lựa chọn 5 | Thông báo số sách còn trong kho | Kết thúc vòng lặp |

## 2. Luồng chương trình

1. Khởi tạo danh sách sách và tập mã đã tồn tại.
2. Hiển thị menu, nhận lựa chọn.
3. Với lựa chọn 1, duyệt kho và in từng cuốn.
4. Với lựa chọn 2, kiểm tra số tiền, gọi `find_pair`, in kết quả.
5. Với lựa chọn 3, phân tích toàn bộ phiếu trước khi in kết quả; nếu có phiếu sai thì chỉ in lỗi.
6. Với lựa chọn 4, kiểm tra tất cả trường dữ liệu, sau đó mới cập nhật danh sách và tập mã.
7. Với lựa chọn 5, in số lượng sách và dừng. Lựa chọn khác báo lỗi và quay lại menu.

## 3. Các bước và chạy tay find_pair với phiếu 200.000đ

**Ý tưởng:** duyệt từng cuốn. Với giá hiện tại `price`, tính `needed = voucher - price`. Tra `needed` trong từ điển trước. Nếu có, trả cuốn đã gặp và cuốn hiện tại. Nếu chưa có, lưu cuốn hiện tại theo giá của nó.

| Cuốn đang xét | Giá cần tìm | Đã có trong từ điển? | Từ điển sau bước |
|---|---:|---|---|
| FH101, 65.000đ | 135.000đ | Chưa | {65.000: FH101} |
| FH102, 120.000đ | 80.000đ | Chưa | {65.000: FH101, 120.000: FH102} |
| FH103, 85.000đ | 115.000đ | Chưa | Thêm 85.000: FH103 |
| FH104, 135.000đ | 65.000đ | Có, FH101 | Trả về (FH101, FH104) |

Thuật toán dừng ngay khi gặp cặp đầu tiên theo thứ tự duyệt kho.

## 4. Tra trước, ghi sau; hai cuốn cùng giá

Nếu ghi giá hiện tại vào từ điển trước khi tra, một cuốn có thể tự ghép với chính nó. Ví dụ kho chỉ có một cuốn giá 120.000đ và phiếu 240.000đ: khi xét cuốn này, phần bù cũng là 120.000đ. Tra trước rồi mới ghi bảo đảm từ điển chỉ chứa các cuốn đứng trước cuốn hiện tại.

Hai cuốn khác nhau cùng giá vẫn ghép được. Với phiếu 170.000đ, FH103 giá 85.000đ được lưu ở lượt trước; khi gặp FH105 cũng giá 85.000đ, thuật toán tra thấy phần bù 85.000đ và trả về FH103 + FH105.

## 5. Số cặp của vét cạn và Big-O

Vét cạn thử mọi cặp chỉ số i < j, số cặp là n(n-1)/2.

- Với 8 cuốn: 8 × 7 / 2 = **28 cặp**.
- Với 200.000 cuốn: 200.000 × 199.999 / 2 = **19.999.900.000 cặp**.

| Cách làm | Thời gian trung bình | Bộ nhớ phụ |
|---|---|---|
| Vét cạn hai vòng lặp | O(n²) | O(1) |
| Bảng băm, duyệt một lượt | O(n) | O(n) |

Bảng băm giúp tra phần bù trung bình O(1), nên toàn bộ lượt tìm trung bình O(n). Trường hợp xấu của bảng băm có thể cao hơn nếu va chạm nhiều, nhưng Python dict xử lý va chạm nội bộ.
