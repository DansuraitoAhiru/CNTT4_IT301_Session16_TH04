# Phân tích và thiết kế: thứ tự lên máy bay Vietjet

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | `passengers` (list) | Danh sách khách theo thứ tự ưu tiên | `Không còn khách chờ` |
| 2| `ticket` (str), `group` (str), `seat` (str) | `Đã check-in VJ1007` | Mã vé sai, mã vé đã check-in, nhóm không hợp lệ, ghế sai định dạng, ghế đã có người |
| 3 | `k_text` (str) | `Mời lên máy bay: VJ1004, VJ1002, VJ1006` | `Số khách phải từ 1 đến n` |
| 4 | Lựa chọn `"4"` (str) | `Còn n khách chờ. Tạm biệt!` | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

## 2. Luồng chương trình

1. Khởi tạo danh sách hành khách bằng `make_passengers()`
2. Hiển thị menu và nhận lựa chọn từ người dùng
3. Xử lý theo lựa chọn:
   - chọn 1: Gọi `boarding_order()` để sắp xếp danh sách và in thứ tự lên máy bay
   - chọn 2: Nhập mã vé, nhóm và ghế; gọi `check_in()` để kiểm tra dữ liệu và thêm khách vào danh sách
   - chọn 3: Nhập số khách cần mời; gọi `board()` để lấy khách theo thứ tự ưu tiên, xóa họ khỏi danh sách chờ và in mã vé
   - chọn 4: In số khách còn chờ và kết thúc chương trình
4. Nếu dữ liệu không hợp lệ, bắt lỗi `ValueError` và in thông báo tương ứng
5. Nếu lựa chọn không hợp lệ, thông báo và quay lại menu

## 3. Khóa so sánh ba tiêu chí

Mỗi hành khách có dạng `[mã vé, nhóm, ghế]`

Sử dụng khóa `(rank, -row, char)` để so sánh:

| Tiêu chí | Cách so sánh | Ý nghĩa |
|---|---|---|
| Nhóm | `rank` tăng dần | Hỗ trợ đặc biệt → SkyBoss → Thường |
| Hàng ghế | `-row` tăng dần | Hàng càng lớn được lên trước |
| Chữ ghế | `char` tăng dần | A → B → C → D → E → F |

Ví dụ: Ghế `31A` đứng trước `31F` vì cùng hàng nhưng chữ A được ưu tiên trước F

## 4. Insertion sort: giải thuật, lưu đồ, chạy tay

**Giải thuật:**

1. Tạo danh sách mới bằng cách sao chép danh sách hành khách ban đầu
2. Duyệt từ phần tử thứ hai (`i = 1`), lấy hành khách hiện tại làm `key`
3. So sánh `key` với các hành khách đứng trước bằng khóa `(rank, -row, char)`
4. Nếu hành khách đứng trước có khóa lớn hơn `key`, dịch hành khách đó sang phải
5. Chèn `key` vào vị trí phù hợp
6. Lặp lại đến hết danh sách và trả về danh sách đã sắp xếp

**Lưu đồ:**

```text
       Bắt đầu
           |
   Sao chép danh sách
           |
        i = 1
           |
        i < n?
       /     \
     Sai     Đúng
      |        |
   Trả kết   key = a[i]
    quả      j = i - 1
      |        |
   Kết thúc  j >= 0 và
             khóa(a[j]) > khóa(key)?
                /       \
              Đúng      Sai
               |          |
          Dịch a[j]     Chèn key
          sang phải    vào a[j+1]
               |          |
           j = j - 1      |
               |          |
           Quay lại ------+
               |
           i = i + 1
               |
           Quay lại i < n
```

**Chạy tay với dữ liệu ban đầu:** 1001, 1002, 1003, 1004, 1005, 1006

| Lượt | Hành khách được chèn | Danh sách sau khi chèn |
|---|---|---|
| Ban đầu | — | 1001, 1002, 1003, 1004, 1005, 1006 |
| 1 | VJ1002 | 1002, 1001, 1003, 1004, 1005, 1006 |
| 2 | VJ1003 | 1002, 1001, 1003, 1004, 1005, 1006 |
| 3 | VJ1004 | 1004, 1002, 1001, 1003, 1005, 1006 |
| 4 | VJ1005 | 1004, 1002, 1001, 1005, 1003, 1006 |
| 5 | VJ1006 | 1004, 1002, 1006, 1001, 1005, 1003 |

**Kết quả cuối cùng:** VJ1004 → VJ1002 → VJ1006 → VJ1005 → VJ1003 → VJ1001