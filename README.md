# Fahasa Gift Voucher CLI

**Instructor demo / teaching reference solution**

Đây là bản mã mẫu dùng để trình diễn bài toán ghép hai cuốn sách có tổng giá đúng bằng phiếu quà tặng, sử dụng bảng băm và duyệt danh sách một lượt.

> **Lưu ý về học thuật:** Đề bài gốc quy định AI-0 (tự làm, không dùng AI). Repository này là bản tham khảo do người hướng dẫn chuẩn bị cho mục đích giảng dạy, không phải bài nộp thể hiện quá trình tự làm của học viên. Học viên cần làm theo quy định của lớp và đề bài.

## Chạy chương trình

Yêu cầu Python 3.10+.

```bash
python main.py
```

## Chạy bộ kiểm tra

```bash
python kiem_tra.py
```

Bộ kiểm tra gồm các nhóm: tìm cặp và xử lý trường hợp biên, nhiều phiếu và thêm sách, hiệu năng với 200.000 cuốn, và kịch bản menu CLI.

## Cấu trúc

- `phieu_qua.py`: dữ liệu mẫu, định dạng/kiểm tra tiền, thuật toán bảng băm, thêm sách.
- `main.py`: giao diện dòng lệnh.
- `kiem_tra.py`: bộ kiểm tra tự động từ bộ đề.
- `PHAN_TICH.md`: phân tích input/output, chạy tay, edge cases và Big-O.

## Ý tưởng cốt lõi

Với mỗi cuốn có giá `price`, tính phần bù `voucher - price`. Tra phần bù trong dict trước, sau đó mới lưu cuốn hiện tại. Thứ tự này ngăn một cuốn tự ghép với chính nó và vẫn xử lý được hai cuốn khác nhau có cùng giá.
