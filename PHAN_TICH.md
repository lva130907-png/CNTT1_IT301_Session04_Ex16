# Phân tích và thiết kế: số cách chọn hộp quà

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `choose_count_v1(n, k)` | Hai số nguyên `n`, `k` | Số cách chọn (số nguyên) | 0 nếu `k < 0`, `k > n` hoặc `n < 0` |
| `choose_count_v2(n, k)` | Hai số nguyên `n`, `k` | Số cách chọn (số nguyên) | 0 nếu `k < 0`, `k > n` hoặc `n < 0` |
| `prize_message(n, k)` | Hai số nguyên `n`, `k` | Chuỗi thông báo số cách chọn | Báo không đủ ô nếu `k > n`; báo dữ liệu không hợp lệ nếu `n <= 0` hoặc `k <= 0` |

## 2. Giải pháp 1

**Ý tưởng:** Dùng công thức Pascal để chia bài toán thành hai trường hợp: chọn hộp cuối hoặc không chọn hộp cuối. Sử dụng `lru_cache` để lưu kết quả đã tính, tránh tính lại bài toán con.

**Minh họa:** `C(5,2) = C(4,1) + C(4,2) = 4 + 6 = 10`.

**Mã giả:**
```text
Nếu k < 0 hoặc k > n: trả về 0
Nếu k = 0 hoặc k = n: trả về 1
Nếu kết quả đã có trong cache: lấy kết quả
Ngược lại:
    Cộng C(n-1, k-1) và C(n-1, k)
    Lưu kết quả
Trả về kết quả
```

**Ba câu hỏi kiểm tra:**
- Cơ sở: `k = 0` hoặc `k = n`, trả về 1
- Phần ghép: Cộng hai trường hợp chọn và không chọn hộp cuối
- Tiến về cơ sở: Mỗi lần gọi giảm `n` đi 1

Độ sâu call stack lớn nhất: `max(k, n-k) + 1` tầng.

## 3. Giải pháp 2

**Ý tưởng:** Dùng công thức tổ hợp, tính kết quả lần lượt bằng vòng lặp và phép chia nguyên. Chọn giá trị nhỏ hơn giữa `k` và `n-k` để giảm số lần lặp.

**Minh họa:** Với 5 hộp chọn 2, tính lần lượt `1 × 5 // 1 = 5`, sau đó `5 × 4 // 2 = 10`.

**Mã giả:**
```text
Nếu k < 0 hoặc k > n: trả về 0
Nếu k = 0 hoặc k = n: trả về 1
k = min(k, n-k)
result = 1
Lặp i từ 1 đến k:
    result = result * (n-i+1) // i
Trả về result
```

Giải pháp không dùng đệ quy nên không có call stack đệ quy.

## 4. Đo thời gian và số lời gọi

| Kích thước | Giải pháp 1 (giây/lần) | Giải pháp 2 (giây/lần) | Lời gọi GP1 | Vòng lặp GP2 |
|---|---:|---:|---:|---:|
| 16 chọn 8 | Chưa đo | Chưa đo | Chưa đo | 8 |
| 18 chọn 9 | Chưa đo | Chưa đo | Chưa đo | 9 |
| 20 chọn 10 | Chưa đo | Chưa đo | Chưa đo | 10 |
| 22 chọn 11 | Chưa đo | Chưa đo | Chưa đo | 11 |

Phiên bản Python và máy đo: Điền sau khi chạy `timeit` trên máy cá nhân.

## 5. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Thời gian (Big-O) | O(n × k) | O(min(k, n-k)) |
| Bộ nhớ phụ, kể cả call stack (Big-O) | O(n × k) | O(1) |
| Kết quả đo | Chưa đo | Chưa đo |
| Dễ đọc, dễ bảo trì | Dễ hiểu nhưng cần ghi nhớ kết quả | Ngắn gọn, dễ theo dõi |
| Phù hợp với bối cảnh | Tốn bộ nhớ hơn | Phù hợp hơn với dữ liệu lớn |

Giải pháp được chọn: Chọn giải pháp 2 cho `prize_message` vì ít vòng lặp, không dùng đệ quy, không lo `RecursionError` và dùng phép chia nguyên nên đảm bảo kết quả chính xác.

## 6. Chạy tay

**Giải pháp 1:**

```text
C(5,2)
├── C(4,1)
│   ├── C(3,0) = 1
│   └── C(3,1)
│       ├── C(2,0) = 1
│       └── C(2,1)
│           ├── C(1,0) = 1
│           └── C(1,1) = 1
└── C(4,2)
    ├── C(3,1) = 4 (đã tính)
    └── C(3,2)
        ├── C(2,1) = 3 (đã tính)
        └── C(2,2) = 1
```

- Bài toán con bị tính lặp: `C(3,1)` và `C(2,1)`, được lấy lại từ cache.
- Có 11 lời gọi tính mới và 2 lời gọi lấy cache, tổng cộng 13 lượt gọi.

**Giải pháp 2:**

| Bước | Phép tính | Kết quả |
|---|---|---:|
| Khởi tạo | `result = 1` | 1 |
| 1 | `1 × 5 // 1` | 5 |
| 2 | `5 × 4 // 2` | 10 |

- Có 2 vòng lặp, không có bài toán con bị tính lặp.