"""Giá tham chiếu: giá thấp thứ k trong một danh mục của Lazada."""


def kth_cheapest_v1(prices, k):
    """Giải pháp 1: Sắp xếp toàn bộ bản sao bằng Selection Sort rồi lấy phần tử thứ k - 1.

    Ý tưởng: Sao chép list prices sang list làm việc, chạy đầy đủ (n - 1) lượt Selection Sort
    để sắp xếp tăng dần toàn bộ danh sách, sau đó trả về phần tử ở chỉ số k - 1.
    Độ phức tạp: Thời gian O(n^2) (luôn thực hiện n*(n-1)/2 phép so sánh), bộ nhớ phụ O(n).
    """
    working = list(prices)
    n = len(working)
    for i in range(n - 1):
        min_idx = i
        for j in range(i + 1, n):
            if working[j] < working[min_idx]:
                min_idx = j
        if min_idx != i:
            working[i], working[min_idx] = working[min_idx], working[i]
    return working[k - 1]


def kth_cheapest_v2(prices, k):
    """Giải pháp 2: Selection Sort từng phần (Partial Selection Sort) — chỉ chạy đúng k lượt.

    Ý tưởng: Sao chép list prices sang list làm việc, chỉ tìm và đưa lần lượt k phần tử nhỏ nhất
    về đầu danh sách (chỉ số 0 .. k - 1) rồi dừng ngay mà không sắp xếp phần còn lại.
    Độ phức tạp: Thời gian O(n * k) (với k nhỏ cố định như k = 3 thì đạt O(n)), bộ nhớ phụ O(n).
    """
    working = list(prices)
    n = len(working)
    for i in range(k):
        min_idx = i
        for j in range(i + 1, n):
            if working[j] < working[min_idx]:
                min_idx = j
        if min_idx != i:
            working[i], working[min_idx] = working[min_idx], working[i]
    return working[k - 1]


def reference_line(prices, k):
    """Dòng hiển thị giá tham chiếu, dùng giải pháp 2 (Partial Selection Sort); kiểm tra dữ liệu trước.

    Ý tưởng: Kiểm tra danh mục rỗng trước, sau đó kiểm tra k trong đoạn [1, len(prices)],
    cuối cùng gọi kth_cheapest_v2 để đảm bảo phản hồi nhanh với danh mục lớn và k nhỏ.
    Độ phức tạp: Thời gian O(n * k), bộ nhớ phụ O(n).
    """
    if not prices:
        return "Không có sản phẩm"
    n = len(prices)
    if k < 1 or k > n:
        return f"k phải từ 1 đến {n}"
    price = kth_cheapest_v2(prices, k)
    return f"Giá thấp thứ {k}: {price} nghìn"


if __name__ == "__main__":
    prices = [259, 99, 149, 389, 129, 99, 459, 75, 199]
    for k in (1, 2, 3, 9):
        print(reference_line(prices, k), "|", kth_cheapest_v1(prices, k), kth_cheapest_v2(prices, k))
    print(reference_line(prices, 0))
    print(reference_line(prices, 10))
    print(reference_line([], 1))
    print("List gốc:", prices)
