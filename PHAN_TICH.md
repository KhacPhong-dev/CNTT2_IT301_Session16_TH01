# Phân tích và thiết kế: bảng giá Bách Hóa Xanh

## 1. Input / Output

Dữ liệu chính của chương trình là danh sách `items`, mỗi phần tử là một cặp `[tên, giá]` (`str`, `int`) lưu theo thứ tự nhập hàng.

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem bảng giá (`sort_by_price`) | Không nhập thêm (đọc từ `items`) | In danh sách xếp theo giá tăng dần, cùng giá thì theo tên tăng dần, dạng `<stt>. <tên> - <giá> đ/kg` | Bẫy 3 (cùng giá): các món bằng giá luôn hiện đúng theo thứ tự tên, lần xem nào cũng giống nhau.<br>Bẫy 4: không làm thay đổi thứ tự nhập của `items`.<br>Bẫy 5: 2.000 mặt hàng xếp trong 3 giây bằng Selection sort. |
| 2. Thêm mặt hàng (`add_item`) | `name` (`str`), `price_text` (`str`) | Thêm `[tên, giá]` vào cuối `items` (tên đã bỏ khoảng trắng hai đầu), in `Đã thêm <tên>` | Tên rỗng/chỉ có khoảng trắng: `Lỗi: Tên mặt hàng không được để trống`.<br>Bẫy 1 (tên trùng, không phân biệt hoa thường): `Lỗi: Mặt hàng đã có: <tên>`.<br>Bẫy 2 (giá < 1000, > 500000, thập phân, âm, chữ, rỗng): `Lỗi: Giá phải là số nguyên từ 1000 đến 500000` (không sửa bảng). |
| 3. Đổi giá (`update_price`) | `name` (`str`), `price_text` (`str`) | Tìm mặt hàng không phân biệt hoa thường, cập nhật giá mới, in `Đã đổi giá <tên_gốc>: <giá_cũ> -> <giá_mới>` | Tên rỗng/khoảng trắng: `Lỗi: Tên mặt hàng không được để trống`.<br>Bẫy 1: `cà chua` và `Cà chua` khớp cùng một mặt hàng.<br>Không tìm thấy: `Lỗi: Không có mặt hàng <tên>`.<br>Bẫy 2 (giá sai): `Lỗi: Giá phải là số nguyên từ 1000 đến 500000` (giữ nguyên giá cũ). |
| 4. Xem k món rẻ nhất (`cheapest`) | `k_text` (`str`) | In `k` mặt hàng đầu tiên của bảng đã xếp tăng dần, dạng `<stt>. <tên> - <giá> đ/kg` | `k` không phải số nguyên hoặc `k < 1` hoặc `k > n` (0, âm, lớn hơn số món, chữ, rỗng): `Lỗi: Số mặt hàng phải từ 1 đến <n>`. |
| 5. Thoát | Lựa chọn `"5"` (`str`) | In `Đang có <n> mặt hàng. Tạm biệt!` và kết thúc chương trình | Không có lỗi. |
| Chọn menu sai | Chuỗi bất kỳ khác `"1"`..`"5"` | Quay lại in menu chính, chương trình không dừng | In `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

Chương trình chia làm 2 phần: `bang_gia.py` xử lý dữ liệu và ném `ValueError` khi có lỗi; `main.py` chạy vòng lặp menu để nhập/xuất và bắt `ValueError`.

```plaintext
Bắt đầu
  items = make_items()
  Lặp mãi mãi:
    In menu chính (1..5)
    Đọc choice = input().strip()

    Nếu choice == "5":
      In "Đang có <len(items)> mặt hàng. Tạm biệt!"
      Thoát vòng lặp

    Nếu choice không nằm trong {"1", "2", "3", "4"}:
      In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
      Quay lại đầu vòng lặp

    Thử (try):
      Nếu choice == "1":
        Gọi sort_by_price(items) và in kết quả bằng show_rows
      Nếu choice == "2":
        Đọc name, price_text
        added_name = add_item(items, name, price_text)
        In "Đã thêm <added_name>"
      Nếu choice == "3":
        Đọc name, price_text
        item_name, old_price, new_price = update_price(items, name, price_text)
        In "Đã đổi giá <item_name>: <old_price> -> <new_price>"
      Nếu choice == "4":
        Đọc k_text
        Gọi cheapest(items, k_text) và in kết quả bằng show_rows
    Bắt ValueError as error:
      In "Lỗi: <error>"
Kết thúc
```

## 3. Selection sort trên bản chép: giải thuật, lưu đồ, chạy tay

### Giải thuật từng bước

- **B1:** Tạo bản chép mới `result` bằng cách sao chép từng cặp `[item[0], item[1]]` từ `items`. Đặt `n = len(result)`.
- **B2:** Cho `i` chạy từ `0` đến `n - 2`:
  - **B2.1:** Gán `min_idx = i` (giả sử phần tử ở vị trí `i` là nhỏ nhất trong đoạn chưa xếp `i .. n - 1`).
  - **B2.2:** Cho `j` chạy từ `i + 1` đến `n - 1`:
    - So sánh `result[j]` với `result[min_idx]`: nếu `result[j][1] < result[min_idx][1]`, hoặc bằng giá nhưng `result[j][0].lower() < result[min_idx][0].lower()` thì cập nhật `min_idx = j`.
  - **B2.3:** Nếu `min_idx != i`, hoán đổi `result[i]` với `result[min_idx]`.
- **B3:** Trả về `result`.

### Lưu đồ

```mermaid
flowchart TD
    A(["Bắt đầu"]) --> B["Chép từng cặp từ items sang result; n = len(result)"]
    B --> C["i = 0"]
    C --> D{"i < n - 1?"}
    D -- "Không" --> K["Trả về result"]
    K --> L(["Kết thúc"])
    D -- "Có" --> E["min_idx = i; j = i + 1"]
    E --> F{"j < n?"}
    F -- "Có" --> G{"result[j] nhỏ hơn result[min_idx]?"}
    G -- "Có" --> H["min_idx = j"]
    G -- "Không" --> I["j = j + 1"]
    H --> I
    I --> F
    F -- "Không" --> J["Nếu min_idx != i thì đổi chỗ result[i] và result[min_idx]"]
    J --> M["i = i + 1"]
    M --> D
```

### Chạy tay trên 5 mặt hàng mẫu

Danh sách ban đầu (`result` sau khi chép từ `make_items()`):
`[["Cải ngọt", 18000], ["Cà chua", 25000], ["Hành lá", 8000], ["Khoai tây", 32000], ["Cà rốt", 22000]]`

- **Lượt 1 (`i = 0`):** Tìm nhỏ nhất từ vị trí `0` đến `4` được `["Hành lá", 8000]` ở vị trí `2`. Đổi chỗ vị trí `0` và `2`.
  - Kết quả: `[["Hành lá", 8000], ["Cà chua", 25000], ["Cải ngọt", 18000], ["Khoai tây", 32000], ["Cà rốt", 22000]]`
- **Lượt 2 (`i = 1`):** Tìm nhỏ nhất từ vị trí `1` đến `4` được `["Cải ngọt", 18000]` ở vị trí `2`. Đổi chỗ vị trí `1` và `2`.
  - Kết quả: `[["Hành lá", 8000], ["Cải ngọt", 18000], ["Cà chua", 25000], ["Khoai tây", 32000], ["Cà rốt", 22000]]`
- **Lượt 3 (`i = 2`):** Tìm nhỏ nhất từ vị trí `2` đến `4` được `["Cà rốt", 22000]` ở vị trí `4`. Đổi chỗ vị trí `2` và `4`.
  - Kết quả: `[["Hành lá", 8000], ["Cải ngọt", 18000], ["Cà rốt", 22000], ["Khoai tây", 32000], ["Cà chua", 25000]]`
- **Lượt 4 (`i = 3`):** Tìm nhỏ nhất từ vị trí `3` đến `4` được `["Cà chua", 25000]` ở vị trí `4`. Đổi chỗ vị trí `3` và `4`.
  - Kết quả: `[["Hành lá", 8000], ["Cải ngọt", 18000], ["Cà rốt", 22000], ["Cà chua", 25000], ["Khoai tây", 32000]]`

Sau khi xếp xong, danh sách gốc `items` vẫn giữ đúng thứ tự nhập ban đầu.

## 4. Số phép so sánh

Với `n` mặt hàng:
- Lượt `i = 0` thực hiện `n - 1` phép so sánh.
- Lượt `i = 1` thực hiện `n - 2` phép so sánh.
- ...
- Lượt `i = n - 2` thực hiện `1` phép so sánh.

Tổng số phép so sánh là: `(n - 1) + (n - 2) + ... + 1 = n * (n - 1) / 2`.

Độ phức tạp thời gian là `O(n^2)`. Với `n = 5` có `5 * 4 / 2 = 10` phép so sánh; với `n = 2000` có `2000 * 1999 / 2 = 1.999.000` phép so sánh.

**Vì sao Selection sort tốn như nhau dù bảng đã gần xếp xong:**
Ở mỗi lượt `i`, để chắc chắn phần tử chọn được là nhỏ nhất trong đoạn còn lại `[i .. n - 1]`, vòng lặp trong `j` bắt buộc phải đi qua toàn bộ các phần tử từ `i + 1` tới `n - 1` và so sánh hết chứ không có cách dừng sớm. Vì vậy dù danh sách ban đầu bị đảo ngược, lộn xộn hay đã gần tăng dần sẵn thì số phép so sánh vẫn luôn là `n * (n - 1) / 2` (chỉ giảm số lần hoán đổi khi `min_idx == i`).

## 5. Chép từng cặp

Nếu chỉ chép list ngoài bằng `items[:]` hoặc `items.copy()` (shallow copy), list mới `result` và list gốc `items` vẫn dùng chung các list con `[tên, giá]` bên trong.

Ví dụ: sau khi gọi `bang_xep = sort_by_price(items)` để lưu lại bảng giá hiện tại, nếu nhân viên chạy `update_price(items, "Cà chua", "7000")` (sửa trực tiếp `items[idx][1] = 7000`), thì phần tử `["Cà chua", ...]` nằm trong `bang_xep` cũng bị đổi giá thành `7000` theo dù không hề sắp xếp lại, làm `bang_xep` sai lệch và mất thứ tự tăng dần. Ngược lại, nếu chỉnh sửa một phần tử trong `bang_xep` thì dữ liệu gốc trong `items` cũng bị sửa theo.

Khi chép từng cặp `[item[0], item[1]]`, mỗi phần tử trong bản chép là một list riêng biệt trong bộ nhớ, nên việc đổi giá ở `items` sau này không làm ảnh hưởng đến bảng đã lấy trước đó.
