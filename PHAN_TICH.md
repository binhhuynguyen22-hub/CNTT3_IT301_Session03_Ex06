# Phân tích lỗi: giao dịch lớn nhất tháng

## 1. largest([]) và cơ sở đúng
hàm largest([]) ban đầu có điều kiện dừng và nó chỉ áp dụng xử lí danh sách có đúng 1 phần tử
nên khi truyền vào danh sách rỗng thì len([])== 1 sẽ bằng False 
chương trình tiếp tục truy cập vào transaction[0] danh sách rỗng thì không có phần tử ở vị trí 0 nên sẽ xảy ra lỗi indexerror

## 2. Cây lời gọi

| List      | Số lời gọi |
| --------- | ---------- |
| [1, 2, 3] | 7          |
| [3, 2, 1] | 3          |

## 3. Số lời gọi đo được với list tăng dần

công thức số lời gọi đo với list tăng dần: T(n) = 2^n -1

| Độ dài | Số lời gọi |
| ------ | ---------- |
| 10     | 1023       |
| 15     | 32767      |
| 20     | 1048575    |

Vì sao list giảm dần nhanh: list giảm dần nhanh vì phần tử đầu tiên luôn lớn hơn phần điều kiện nên if đúng. hàm sẽ gọi đệ quy mỗi lần ở 1 tầng và không tính lại kết quả

## 4. Phần ghép mới; số lời gọi; Big-O
sau khi sửa thì mỗi tầng chỉ gọi đệ quy 1 lần
Số lời gọi: n với list có n phần tử.
Độ phức tạp theo số lời gọi: O(n).
Độ phức tạp thời gian thực tế, tính cả cắt list: O(n^2).
## 5. Chi phí sao chép lát cắt
Mỗi lần gọi transactions[1:], Python tạo một list mới.
Độ phức tạp sao chép là O(n²).
## 6. Bộ dữ liệu thử

| Đầu vào     | Kết quả mong đợi | Kết quả sau khi sửa |
| ----------- | ---------------- | ------------------- |
| []          | None             | None                |
| [75000]     | 75000            | 75000               |
| [1,2,3]     | 3                | 3                   |
| [5,10,10,3] | 10               | 10                  |