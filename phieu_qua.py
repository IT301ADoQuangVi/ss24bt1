"""Nghiep vu ghep sach theo phieu qua tang Fahasa bang bang bam."""


def make_books():
    """Du lieu mau theo thu tu nhap kho."""
    return [
        ("FH101", "Dế Mèn phiêu lưu ký", 65000),
        ("FH102", "Tuổi thơ dữ dội", 120000),
        ("FH103", "Số đỏ", 85000),
        ("FH104", "Đất rừng phương Nam", 135000),
        ("FH105", "Truyện Kiều", 85000),
        ("FH106", "Nhật ký trong tù", 50000),
        ("FH107", "Vợ nhặt", 45000),
        ("FH108", "Lão Hạc", 115000),
    ]


def money(value):
    """Dinh dang so tien theo dang 120.000đ."""
    return "{:,}".format(value).replace(",", ".") + "đ"


def check_amount(text):
    """Kiem tra va chuyen chuoi tien thanh so nguyen."""
    t = text.strip().replace(".", "")
    if not t.isdigit() or not 1000 <= int(t) <= 5000000:
        raise ValueError("Số tiền phải là số nguyên từ 1000 đến 5000000")
    return int(t)


def find_pair(books, voucher):
    """Tim cap sach khac nhau co tong gia bang voucher bang mot luot duyet."""
    seen = {}

    for book in books:
        price = book[2]
        needed = voucher - price

        if needed in seen:
            return seen[needed], book

        if price not in seen:
            seen[price] = book

    return None


def find_many(books, text):
    """Tim cap sach cho nhieu phieu, giu thu tu phieu va bao loi dung vi tri."""
    parts = [part.strip() for part in text.split(";")]
    valid_parts = [part for part in parts if part]

    if not valid_parts:
        raise ValueError("Chưa nhập phiếu nào")

    results = []
    voucher_index = 0

    for part in parts:
        if not part:
            continue

        voucher_index += 1
        try:
            voucher = check_amount(part)
        except ValueError as error:
            raise ValueError("Phiếu thứ %d: %s" % (voucher_index, error))

        results.append((voucher, find_pair(books, voucher)))

    return results


def add_book(books, codes, code, name, price_text):
    """Kiem tra day du du lieu roi moi cap nhat kho va tap ma sach."""
    import re

    normalized_code = code.strip().upper()
    normalized_name = name.strip()

    if re.fullmatch(r"FH\d{3}", normalized_code) is None:
        raise ValueError("Mã sách phải có dạng FH và 3 chữ số")

    if normalized_code in codes:
        raise ValueError("Mã sách đã có: " + normalized_code)

    if not 1 <= len(normalized_name) <= 40:
        raise ValueError("Tên sách phải có từ 1 đến 40 ký tự")

    price = check_amount(price_text)
    new_book = (normalized_code, normalized_name, price)

    books.append(new_book)
    codes.add(normalized_code)

    return new_book
