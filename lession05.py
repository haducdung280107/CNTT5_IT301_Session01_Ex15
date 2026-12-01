def _normalize_code(code):
    """Chuẩn hóa mã khách: bỏ khoảng trắng hai đầu và chuyển thành chữ hoa."""
    return code.strip().upper()
def loyal_customers(buyers, min_orders):
    """Trả về list mã khách có từ min_orders đơn trở lên, xếp tăng dần theo mã."""
    normalized = [_normalize_code(b) for b in buyers]
    result = []
    for code in normalized:
        if normalized.count(code) >= min_orders and code not in result:
            result.append(code)
    result.sort()
    return result
def loyal_customers_fast(buyers, min_orders):
    """Giải pháp nhanh hơn: chuẩn hóa, sắp xếp rồi đếm từng cụm mã giống nhau."""
    if not buyers or min_orders <= 0:
        return []
    sorted_codes = sorted(_normalize_code(b) for b in buyers)
    result = []
    current_code = sorted_codes[0]
    current_count = 1
    for code in sorted_codes[1:]:
        if code == current_code:
            current_count += 1
        else:
            if current_count >= min_orders:
                result.append(current_code)
            current_code = code
            current_count = 1

    if current_count >= min_orders:
        result.append(current_code)

    return result


if __name__ == "__main__":
    sample = ["KH03", "KH01", "kh03 ", "KH02", " kh01", "KH03"]
    print("Danh sách đơn:", sample)
    print("loyal_customers:", loyal_customers(sample, 2))
    print("loyal_customers_fast:", loyal_customers_fast(sample, 2))
