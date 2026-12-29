# Phân tích lỗi: trung bình trượt lượt tìm kiếm khách sạn

Mã cũ của `window_sums` (đánh số dòng):

```python
 1 def window_sums(counts, k):
 3     total = sum(counts[:k])
 4     result = [total]
 5     for i in range(k, len(counts)):
 6         total += counts[i]
 7         result.append(total)
 8     return result
```

Dãy giờ: `counts = [40, 55, 70, 120, 90, 60, 30, 85]` (n = 8, chỉ số 0 đến 7).

## 1. Chạy tay mã hiện tại (k = 3)

`total = sum(counts[:3]) = 40 + 55 + 70 = 165`, `result = [165]` (cửa sổ đầu đúng).

| i | counts[i] | total sau vòng (mã cũ) | Tổng đúng của cửa sổ | Giờ đáng lẽ phải trừ |
|---|---|---|---|---|
| 3 | 120 | 165 + 120 = **285** | 55 + 70 + 120 = **245** | counts[0] = 40 |
| 4 | 90 | 285 + 90 = **375** | 70 + 120 + 90 = **280** | counts[1] = 55 |
| 5 | 60 | 375 + 60 = **435** | 120 + 90 + 60 = **270** | counts[2] = 70 |
| 6 | 30 | 435 + 30 = **465** | 90 + 60 + 30 = **180** | counts[3] = 120 |
| 7 | 85 | 465 + 85 = **550** | 60 + 30 + 85 = **175** | counts[4] = 90 |

Mã cũ ra `[165, 285, 375, 435, 465, 550]`; chia 3 được `55.0 95.0 125.0 145.0 155.0 183.3`, đúng như phản ánh. Giá trị cuối 550 chính là tổng cả 8 giờ: tổng bị cộng dồn.

## 2. Dòng làm tổng chỉ tăng

**Dòng 6, `total += counts[i]`**: chỉ cộng giờ mới vào mà không trừ giờ vừa ra khỏi cửa sổ. Trái với **bước B3** của giải thuật ("cộng giờ mới và trừ giờ vừa ra khỏi cửa sổ"). Cửa sổ k giờ trượt một vị trí thì nhận `counts[i]` và mất `counts[i - k]`, nên dòng đúng là `total += counts[i] - counts[i - k]`.

Ở vòng i = 3 (k = 3), giờ phải trừ là `counts[3 - 3]` = `counts[0]` = **40**.

## 3. Vì sao k = 8 vẫn đúng

Với k = 8 = n: `sum(counts[:8]) = 550` đã là tổng cả dãy, và `range(8, 8)` **rỗng**, nên vòng lặp (nơi có lỗi) **không chạy lần nào**. Kết quả `[550]` đúng, trung bình 68,8 đúng. Lỗi chỉ nằm ở bước trượt, mà k = n không có bước trượt nào.

Bài học về dữ liệu thử: phải chọn dữ liệu làm hàm **chạy qua đường có lỗi**. Cần ít nhất một bước trượt (k < n, ví dụ k = 3 hoặc k = 7), nhiều giá trị k khác nhau, và nên đối chiếu với cách tính lại từ đầu `sum(counts[i:i + k])` trên dữ liệu nhỏ. Mình đã chạy k = 7 để kiểm chứng: mã cũ ra `[465, 550]`, đúng là `[465, 510]`.

## 4. k lớn hơn số giờ (k = 9)

Mã cũ: `sum(counts[:9])`. Lát cắt vượt quá độ dài vẫn không lỗi, chỉ lấy hết cả list nên ra 550; vòng `range(9, 8)` rỗng; kết quả `[550]` và 550 / 9 = **61,1**: một điểm đáng lẽ không tồn tại.

Theo đặc tả phải trả `[]`: số cửa sổ là n - k + 1 = 0, không cửa sổ nào đủ k giờ; `average_line` thấy list rỗng nên in `(không đủ dữ liệu)`.

Vì sao `[]` hợp lý hơn báo lỗi: k lớn hơn số giờ không phải là đầu vào **sai**, nó chỉ là dữ liệu **chưa đủ** (ví dụ đầu ngày mới có vài giờ), một tình huống bình thường mà biểu đồ cần xử lý êm bằng "không đủ dữ liệu". Báo lỗi sẽ làm dừng trang vì một trạng thái hợp lệ. Còn k ≤ 0 mới là đầu vào sai.

## 5. k = 0

`ZeroDivisionError` phát sinh ở **`moving_average`** (`total / k` với k = 0), vì `window_sums` mã cũ với k = 0 vẫn trả một list (tổng của lát cắt rỗng là 0) rồi mới đến phép chia.

Nên báo `ValueError("k phải lớn hơn 0")` **ngay trong `window_sums`**: (1) k ≤ 0 là đầu vào sai, chặn ở cửa vào cho thông báo rõ nghĩa thay vì lỗi chia cho 0 khó hiểu; (2) mọi hàm gọi `window_sums` (`moving_average`, `average_line`) tự được bảo vệ, không phải thêm kiểm tra ở nhiều chỗ; (3) k âm cũng bị bắt: `counts[:-3]` là lát cắt "bỏ ba giờ cuối" chứ không phải lỗi, nên nếu không chặn thì cho kết quả sai lặng lẽ.

## 6. Chạy tay sau khi sửa (k = 3)

Mã sửa: `total += counts[i] - counts[i - k]`. Tổng đầu 165.

| i | Cộng | Trừ | total |
|---|---|---|---|
| (đầu) | | | 165 |
| 3 | + counts[3] = 120 | − counts[0] = 40 | 245 |
| 4 | + counts[4] = 90 | − counts[1] = 55 | 280 |
| 5 | + counts[5] = 60 | − counts[2] = 70 | 270 |
| 6 | + counts[6] = 30 | − counts[3] = 120 | 180 |
| 7 | + counts[7] = 85 | − counts[4] = 90 | 175 |

Sáu tổng: `[165, 245, 280, 270, 180, 175]`; chia 3: `55.0 81.7 93.3 90.0 60.0 58.3`. Trung bình cao nhất là **93,3** (280 / 3), cửa sổ gồm các giờ có chỉ số 2, 3, 4 (70, 120 và 90 lượt; nếu đánh số giờ từ 1 thì là giờ 3, 4, 5).

## 7. Số phép tính và độ phức tạp

n = 200.000 giờ, k = 50.000: có n − k + 1 = 150.001 cửa sổ.

- **Tính lại từ đầu** (`sum(counts[i:i + k])` cho từng cửa sổ): mỗi cửa sổ khoảng k − 1 phép cộng, tổng khoảng 150.001 × 49.999 ≈ **7,5 tỉ phép cộng**. Độ phức tạp **O((n − k + 1) · k)** (xấu nhất cỡ n²/4 khi k ≈ n/2).
- **Cửa sổ trượt:** tổng đầu cần k − 1 = 49.999 phép cộng; mỗi bước trượt một phép cộng và một phép trừ, 150.000 bước nên 300.000 phép; tổng khoảng **350.000 phép**. Độ phức tạp **O(n)**, độc lập với k.

Bộ nhớ phụ: O(n − k + 1) cho list kết quả, O(1) cho biến `total`. Đo thật: 200.000 giờ với k = 50.000 xong trong khoảng 0,01 giây (giới hạn 2 giây).

## 8. Bộ dữ liệu thử

"Mã cũ" là mã chưa sửa (chạy thật). Dãy nhỏ `[40, 55, 70]` và dãy 8 giờ ở trên.

| Dữ liệu | Kết quả mong đợi | Kết quả sau khi sửa | Mã cũ |
|---|---|---|---|
| k = 1, `[40, 55, 70]` | `[40, 55, 70]` (chính dãy gốc) | `[40, 55, 70]` ✔ | `[40, 95, 165]` ✘ |
| k = n = 3, `[40, 55, 70]` | `[165]` (một cửa sổ) | `[165]` ✔ | `[165]` |
| k = n + 1 = 4, `[40, 55, 70]` | `[]` | `[]` ✔ | `[165]` ✘ |
| Dãy rỗng, k = 1 | `[]` | `[]` ✔ | `[0]` ✘ |
| k = 0 hoặc k = -3 | `ValueError: k phải lớn hơn 0` | đúng ✔ | `ZeroDivisionError` (k = 0) ✘ |
| k = 7, dãy 8 giờ | `[465, 510]` | `[465, 510]` ✔ | `[465, 550]` ✘ |
| k = 8, dãy 8 giờ | `[550]` | `[550]` ✔ | `[550]` (đúng nhờ vòng lặp không chạy) |

`python luot_tim_kiem.py` in đúng 5 dòng của đề và `pytest -q` xanh cả 6 test (gồm 300 lần đối chiếu với cách tính lại).
