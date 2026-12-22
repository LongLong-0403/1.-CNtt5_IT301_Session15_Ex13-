# Đề xuất và phân tích giải pháp: giá tham chiếu

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `kth_cheapest_v1` | `prices` (`list[int]`), `k` (`int`, `1 <= k <= len(prices)`) | `int`: giá thấp thứ `k` | Bẫy 1: giá trùng vẫn tính riêng từng món.<br>Bẫy 4: không sửa list gốc.<br>Bẫy 5: chạy chậm do `O(n^2)`. |
| `kth_cheapest_v2` | `prices` (`list[int]`), `k` (`int`, `1 <= k <= len(prices)`) | `int`: giá thấp thứ `k` (cùng kết quả với `v1`) | Bẫy 1: tính cả giá trùng.<br>Bẫy 4: không sửa list gốc.<br>Bẫy 5: chạy nhanh, đạt dưới 2 giây. |
| `reference_line` | `prices` (`list[int]`), `k` (`int`) | `str`: `"Giá thấp thứ <k>: <giá> nghìn"` | Bẫy 3: `prices` rỗng -> `"Không có sản phẩm"` (kiểm tra trước).<br>Bẫy 2: `k < 1` hoặc `k > len(prices)` -> `"k phải từ 1 đến <n>"`. |

## 2. Giải pháp 1: ý tưởng, minh họa, giải thuật từng bước

**Ý tưởng (Selection Sort toàn bộ):**
Tạo một bản sao của `prices` để tránh làm thay đổi dữ liệu gốc, sau đó dùng Selection Sort sắp xếp tăng dần toàn bộ danh sách. Khi sắp xếp xong, chỉ cần lấy phần tử ở vị trí `k - 1`.

**Minh họa:**
Với `[259, 99, 149, 389, 129, 99, 459, 75, 199]` và `k = 3`: sắp xếp hết thành `[75, 99, 99, 129, 149, 199, 259, 389, 459]`, lấy phần tử chỉ số `2` là `99`.

**Giải thuật:**
- **B1**: Copy `working = list(prices)`, `n = len(working)`.
- **B2**: Cho `i` chạy từ `0` đến `n - 2`:
  - Tìm vị trí `min_idx` có giá nhỏ nhất trong đoạn từ `i` đến `n - 1`.
  - Đổi chỗ `working[i]` và `working[min_idx]` nếu khác nhau.
- **B3**: Trả về `working[k - 1]`.

## 3. Giải pháp 2: ý tưởng, minh họa, giải thuật từng bước

**Ý tưởng (Selection Sort từng phần — chỉ chạy k lượt):**
Vì chỉ cần lấy giá thấp thứ `k` nên không cần sắp xếp toàn bộ danh sách. Ta chỉ chạy đúng `k` lượt đầu tiên của Selection Sort trên bản sao `working` để đưa `k` giá nhỏ nhất về đầu danh sách rồi dừng ngay và trả về `working[k - 1]`.

**Minh họa:**
Với `[259, 99, 149, 389, 129, 99, 459, 75, 199]` và `k = 3`: sau 3 lượt đưa được `75`, `99`, `99` về 3 vị trí đầu tiên là dừng, không cần sắp xếp 6 phần tử còn lại -> trả về `99`.

**Giải thuật:**
- **B1**: Copy `working = list(prices)`, `n = len(working)`.
- **B2**: Cho `i` chạy từ `0` đến `k - 1`:
  - Tìm vị trí `min_idx` có giá nhỏ nhất trong đoạn từ `i` đến `n - 1`.
  - Đổi chỗ `working[i]` và `working[min_idx]` nếu khác nhau.
- **B3**: Trả về `working[k - 1]`.

## 4. Số phép so sánh và số đo

Công thức ước lượng theo `n` và `k`:
- Giải pháp 1: `n * (n - 1) / 2`
- Giải pháp 2: xấp xỉ `n * k` (chính xác hơn là `(n - 1) + (n - 2) + ... + (n - k)`)

Kết quả kiểm chứng bằng biến đếm và `timeit` với `k = 3`, dữ liệu ngẫu nhiên cố định seed (`random.Random(42)`):

| n | Giải pháp 1 (đếm) | Giải pháp 2 (đếm) | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---|---|---|---|
| 1.000 | 499.500 | 2.994 | 14.16 | 0.136 |
| 2.000 | 1.999.000 | 5.994 | 59.34 | 0.177 |
| 4.000 | 7.998.000 | 11.994 | 277.19 | 0.365 |

Phiên bản Python, máy đo: Python 3.12.2, Windows 11, CPU Intel (64-bit).

## 5. So sánh theo 5 tiêu chí

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Thời gian (Big-O) | `O(n^2)` | `O(n * k)` (với `k = 3` là `O(n)`) |
| Bộ nhớ phụ (Big-O) | `O(n)` | `O(n)` |
| Kết quả đo | Rất chậm khi `n` lớn (`277 ms` với `n = 4.000`), không đạt Bẫy 5 | Rất nhanh (`0.365 ms` với `n = 4.000`), vượt Bẫy 5 dễ dàng |
| Dễ đọc, dễ bảo trì | Dễ hiểu, viết theo Selection Sort cơ bản | Dễ hiểu tương đương, chỉ đổi vòng lặp ngoài chạy tới `k` |
| Phù hợp bối cảnh | Không phù hợp vì lãng phí thời gian sắp xếp hết danh mục | Rất phù hợp với trang đăng bán (`k` nhỏ, gọi nhiều lần) |

## 6. Lựa chọn và lý do

Chọn **Giải pháp 2 (`kth_cheapest_v2`)** cho `reference_line` vì cùng độ dễ đọc và bộ nhớ phụ `O(n)` nhưng nhanh hơn Giải pháp 1 hàng trăm lần khi `k = 3`, đáp ứng tốt yêu cầu 100 lượt gọi trên 5.000 sản phẩm trong dưới 2 giây.

**Khi nào lựa chọn này không còn tốt?**
- Khi `k` lớn (gần bằng `n` hoặc `n/2`), độ phức tạp `O(n * k)` sẽ tăng lên thành `O(n^2)`, lúc đó không còn nhanh hơn Giải pháp 1.
- Khi cần tra cứu nhiều mức `k` khác nhau trên cùng một danh mục, việc sắp xếp trước một lần rồi tra cứu theo chỉ số sẽ tiết kiệm hơn là gọi lại hàm nhiều lần.

## 7. Chạy tay (k = 3)

Đầu vào: `[259, 99, 149, 389, 129, 99, 459, 75, 199]` (`n = 9, k = 3`).

**Giải pháp 1 (`kth_cheapest_v1`):**
- Lượt 1 (8 so sánh): `[75, 99, 149, 389, 129, 99, 459, 259, 199]`
- Lượt 2 (7 so sánh): `[75, 99, 149, 389, 129, 99, 459, 259, 199]`
- Lượt 3 (6 so sánh): `[75, 99, 99, 389, 129, 149, 459, 259, 199]`
- Lượt 4 (5 so sánh): `[75, 99, 99, 129, 389, 149, 459, 259, 199]`
- Lượt 5 (4 so sánh): `[75, 99, 99, 129, 149, 389, 459, 259, 199]`
- Lượt 6 (3 so sánh): `[75, 99, 99, 129, 149, 199, 459, 259, 389]`
- Lượt 7 (2 so sánh): `[75, 99, 99, 129, 149, 199, 259, 459, 389]`
- Lượt 8 (1 so sánh): `[75, 99, 99, 129, 149, 199, 259, 389, 459]`
-> Tổng **36 phép so sánh**, kết quả `working[2] = 99`.

**Giải pháp 2 (`kth_cheapest_v2`):**
- Lượt 1 (8 so sánh): `[75, 99, 149, 389, 129, 99, 459, 259, 199]`
- Lượt 2 (7 so sánh): `[75, 99, 149, 389, 129, 99, 459, 259, 199]`
- Lượt 3 (6 so sánh): `[75, 99, 99, 389, 129, 149, 459, 259, 199]`
-> Dừng sau 3 lượt, tổng **21 phép so sánh**, kết quả `working[2] = 99`.
