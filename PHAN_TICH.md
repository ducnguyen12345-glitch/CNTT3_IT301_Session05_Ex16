# Phân tích và thiết kế: xoay vòng lượt ưu tiên

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `rotate_v1(drivers, k)` | drivers: list; k: int | List mới sau khi xoay | Rỗng trả []; k = 0 hoặc bội số n trả list giống ban đầu; k âm xoay phải; một phần tử trả list đó |
| `rotate_v2(drivers, k)` | drivers: list; k: int | List mới sau khi xoay | Xử lý tương tự GP1; dùng phép % để xử lý k lớn và k âm |
| `next_round_message(drivers, k)` | drivers: list; k: int | Chuỗi thông báo gồm tài xế đầu và tối đa hai người tiếp theo | List rỗng trả "Chưa có tài xế nào trong hàng."; một người thì phần tiếp theo để trống |

## 2. Giải pháp 1

Ý tưởng: Sao chép danh sách ban đầu bằng copy() để không làm thay đổi dữ liệu gốc. Nếu k dương, sử dụng pop(0) lấy tài xế đầu hàng và append() đưa xuống cuối hàng. Nếu k âm, sử dụng pop() lấy tài xế cuối và insert(0, ...) đưa lên đầu hàng

Minh họa trên ví dụ ở mục 1:
Ban đầu:  ["An", "Bình", "Chi", "Dũng", "Em"]
Sau lượt 1: ["Bình", "Chi", "Dũng", "Em", "An"]
Sau lượt 2: ["Chi", "Dũng", "Em", "An", "Bình"]

Mã giả:
Bắt đầu
    Sao chép drivers thành result

    Nếu result rỗng:
        Trả về result

    Nếu k >= 0:
        Lặp k lần:
            Lấy phần tử đầu bằng pop(0)
            Đưa phần tử vừa lấy xuống cuối bằng append()

    Ngược lại:
        Lặp |k| lần:
            Lấy phần tử cuối bằng pop()
            Đưa phần tử vừa lấy lên đầu bằng insert(0)

    Trả về result
Kết thúc

## 3. Giải pháp 2

Ý tưởng: Sử dụng phép chia lấy dư để chuẩn hóa số lượt xoay về khoảng từ 0 đến n - 1. Sau đó dùng slicing chia danh sách thành hai phần và ghép phần sau lên trước phần đầu. Cách này không cần lặp từng lượt nên phù hợp với danh sách lớn

Minh họa trên ví dụ ở mục 1:
Ban đầu: ["An", "Bình", "Chi", "Dũng", "Em"]
Với k = 2: steps = 2 % 5
Cắt danh sách:  drivers[2:]  # ["Chi", "Dũng", "Em"]
                drivers[:2]  # ["An", "Bình"]
Ghép hai phần: ["Chi", "Dũng", "Em"] + ["An", "Bình"]
Kết quả: ["Chi", "Dũng", "Em", "An", "Bình"]

Mã giả:
Bắt đầu
    n = độ dài drivers

    Nếu n = 0:
        Trả về list rỗng

    steps = k chia lấy dư n

    result = drivers[steps:] + drivers[:steps]

    Trả về result
Kết thúc

## 4. Đo thời gian và số thao tác

| Kích thước | Giải pháp 1 (giây) | Giải pháp 2 (giây) | Số thao tác GP1 | Số thao tác GP2 |
|---|---|---|---|---|
| 10.000 | 0.187673	| 0.000037 | 99.980.001 | 20.000 |
| 20.000 | 0.706641	| 0.000237 | 399.960.001 | 40.000 |
| 40.000 | 2.899173 | 0.000777 | 1.599.920.001 | 80.000 |
Phiên bản Python và máy đo:
- Python: 3.12.10
- Hệ điều hành: Windows 11

## 5. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Thời gian (Big-O) | O(n × k), xấu nhất O(n²) | O(n) |
| Bộ nhớ phụ (Big-O) | O(n) | O(n) |
| Kết quả đo | Thời gian tăng nhanh khi n tăng | Nhanh hơn rõ rệt khi n lớn |
| Dễ đọc, dễ bảo trì | Dễ hiểu vì mô phỏng đúng thao tác thực tế | Code ngắn gọn, dễ bảo trì |
| Phù hợp với bối cảnh | Phù hợp minh họa cách xoay từng lượt, không phù hợp dữ liệu lớn | Phù hợp với 100.000 tài xế và yêu cầu dưới 1 giây |

Giải pháp được chọn và lý do: Mình chọn giải pháp 2 (slicing) để sử dụng trong hàm next_round_message()

Lý do: Giải pháp 2 có độ phức tạp thời gian O(n), trong khi giải pháp 1 có độ phức tạp O(n²) trong trường hợp k gần bằng n. Với dữ liệu 100.000 tài xế và số lượt xoay gần bằng số tài xế, slicing giúp giảm đáng kể thời gian xử lý. Ngoài ra, giải pháp 2 vẫn xử lý được k âm, k lớn hơn n và không làm thay đổi danh sách gốc

## 6. Chạy tay

| Bước | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Ban đầu | An, Bình, Chi, Dũng, Em | An, Bình, Chi, Dũng, Em |
| 1 | Bình, Chi, Dũng, Em, An | |
| 2 | Chi, Dũng, Em, An, Bình | |
| 3 | Dũng, Em, An, Bình, Chi | |
| 4 | Em, An, Bình, Chi, Dũng | |
| 5 | An, Bình, Chi, Dũng, Em | |
| 6 | Bình, Chi, Dũng, Em, An | |
| 7 | Chi, Dũng, Em, An, Bình | Chi, Dũng, Em, An, Bình |


Số tham chiếu phải dịch: giải pháp 1: 7 x (5-1) = 28, giải pháp 2: 5 + 5 = 10 
