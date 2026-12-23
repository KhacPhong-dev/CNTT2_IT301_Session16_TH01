"""Bảng giá rau củ trong ngày của Bách Hóa Xanh: xem tăng dần theo giá, thêm, đổi giá, món rẻ nhất."""


def make_items():
    """Có sẵn. Dữ liệu mẫu: list các cặp [tên mặt hàng, giá (đồng/kg)] theo thứ tự nhập."""
    return [["Cải ngọt", 18000], ["Cà chua", 25000], ["Hành lá", 8000], ["Khoai tây", 32000], ["Cà rốt", 22000]]


def check_price(text):
    """Giá là số nguyên từ 1000 đến 500000; sai thì ValueError."""
    s = text.strip()
    if not s.isdigit():
        raise ValueError("Giá phải là số nguyên từ 1000 đến 500000")
    try:
        price = int(s)
    except ValueError:
        raise ValueError("Giá phải là số nguyên từ 1000 đến 500000")
    if price < 1000 or price > 500000:
        raise ValueError("Giá phải là số nguyên từ 1000 đến 500000")
    return price


def find_index(items, name):
    """Vị trí mặt hàng có tên name (không phân biệt hoa thường, bỏ khoảng trắng hai đầu); không có thì -1."""
    target = name.strip().lower()
    for i in range(len(items)):
        if items[i][0].strip().lower() == target:
            return i
    return -1


def add_item(items, name, price_text):
    """Thêm mặt hàng mới vào cuối; trả tên đã bỏ khoảng trắng."""
    clean_name = name.strip()
    if not clean_name:
        raise ValueError("Tên mặt hàng không được để trống")
    if find_index(items, clean_name) != -1:
        raise ValueError(f"Mặt hàng đã có: {clean_name}")
    price = check_price(price_text)
    items.append([clean_name, price])
    return clean_name


def update_price(items, name, price_text):
    """Đổi giá mặt hàng đã có; trả (tên, giá cũ, giá mới)."""
    clean_name = name.strip()
    if not clean_name:
        raise ValueError("Tên mặt hàng không được để trống")
    idx = find_index(items, clean_name)
    if idx == -1:
        raise ValueError(f"Không có mặt hàng {clean_name}")
    new_price = check_price(price_text)
    old_price = items[idx][1]
    items[idx][1] = new_price
    return items[idx][0], old_price, new_price


def sort_by_price(items):
    """List MỚI các cặp xếp giá tăng dần, cùng giá thì theo tên; Selection sort, không sửa items."""
    result = [[item[0], item[1]] for item in items]
    n = len(result)
    for i in range(n - 1):
        min_idx = i
        min_price = result[i][1]
        min_name = result[i][0].lower()
        for j in range(i + 1, n):
            price = result[j][1]
            if price < min_price or (price == min_price and result[j][0].lower() < min_name):
                min_idx = j
                min_price = price
                min_name = result[j][0].lower()
        if min_idx != i:
            result[i], result[min_idx] = result[min_idx], result[i]
    return result


def cheapest(items, k_text):
    """k mặt hàng rẻ nhất (k từ 1 đến số mặt hàng), theo thứ tự tăng dần."""
    n = len(items)
    s = k_text.strip()
    if not s.isdigit():
        raise ValueError(f"Số mặt hàng phải từ 1 đến {n}")
    try:
        k = int(s)
    except ValueError:
        raise ValueError(f"Số mặt hàng phải từ 1 đến {n}")
    if k < 1 or k > n:
        raise ValueError(f"Số mặt hàng phải từ 1 đến {n}")
    return sort_by_price(items)[:k]
