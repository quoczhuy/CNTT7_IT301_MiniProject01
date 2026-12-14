# PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT VOLTGO STATION

- **Họ tên:** Huỳnh Quốc Huy
- **Lớp:** CNTT7
- **Link repository:** https://github.com/quoczhuy/CNTT7_IT301_MiniProject01
- **Máy đo (CPU, hệ điều hành) và phiên bản Python:** Apple M3 Pro, macOS 26.7.3, Python 3.14.6

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng | Cấu trúc đã chọn | Thao tác chính và Big-O | Lý do chọn | Phương án đã loại và vì sao |
|---|---|---|---|---|
| Hàng xe chờ (FR-01, FR-05) | Hàng đợi liên kết đơn `LinkedQueue` (`head`, `tail`, `_size`) | `enqueue`: $O(1)$, `dequeue`: $O(1)$, `size`: $O(1)$, kiểm tra trùng: $O(n)$ | Vào cuối ra đầu (FIFO) đều đạt $O(1)$ thật sự nhờ con trỏ `head`/`tail`, không phải dời phần tử và tuân thủ ràng buộc tự cài bằng `Node` (C-02). | Python `list` (`append` + `pop(0)`): `pop(0)` tốn $O(n)$ do phải dịch toàn bộ phần tử còn lại sang trái; `deque`: vi phạm C-02 với `LinkedQueue`. |
| Gọi xe luân phiên ưu tiên/thường (FR-06) | Hai `LinkedQueue` (`hang_uu_tien`, `hang_thuong`) kết hợp biến đếm `_lien_tiep` | `goi_xe`: $O(1)$, `so_xe_cho`: $O(1)$ | Tách 2 hàng FIFO giúp kiểm tra kích thước, lấy xe đầu hàng và reset/tăng bộ đếm luân phiên (tối đa 3 xe ưu tiên liên tiếp) chỉ trong $O(1)$. | Gộp chung 1 hàng đợi hoặc dùng heap/hàng đợi ưu tiên: làm phức tạp logic chống bỏ đói (starvation) của xe thường hoặc tăng chi phí thao tác lên $O(\log n)$. |
| Xe rời hàng chờ (FR-07) | Duyệt tuyến tính danh sách liên kết đơn trong `LinkedQueue.roi_hang` | `roi_hang`: $O(n)$ | Có thể ngắt node ở đầu, giữa hoặc cuối bằng cách cập nhật con trỏ `next` và `head`/`tail` ngay trên hàng hiện có, không tốn bộ nhớ phụ. | Tạo cấu trúc phụ `dict`/`set` để tra cứu $O(1)$: bị cấm theo ràng buộc C-03; dùng mảng tĩnh `list.remove`: vẫn $O(n)$ nhưng làm `dequeue` thành $O(n)$. |
| Lịch sạc có Hoàn tác, Làm lại (FR-03) | Danh sách `list` (`ds_lich`) + hai ngăn xếp `LinkedStack` (`_lich_su`, `_lam_lai`) | `dat_lich`: $O(n)$ (kiểm tra trùng), `huy_lich`: $O(n)$, `hoan_tac` (huỷ): $O(n)$, `hoan_tac` (đặt): $O(1)$, `lam_lai` (đặt/huỷ): $O(1)$ / $O(n)$ | `list` giữ đúng thứ tự lượt và hỗ trợ khôi phục lại đúng `vi_tri` khi hoàn tác huỷ; hai `LinkedStack` lưu thao tác theo LIFO ($O(1)$ `push`/`pop`/`clear`). | Dùng 1 `LinkedStack` hoặc sao chép toàn bộ `ds_lich` (snapshot) mỗi thao tác: tốn $O(n)$ bộ nhớ cho mỗi lịch sử và không làm lại được nếu thiếu ngăn xếp `_lam_lai`. |
| Danh sách 5 xe vừa gọi (FR-06) | `collections.deque(maxlen=5)` | `append`: $O(1)$ | Tự động giữ tối đa 5 xe gần nhất, khi thêm xe mới ở cuối tự đẩy xe cũ nhất ở đầu ra trong $O(1)$, giữ đúng thứ tự cũ trước mới sau. | `list` + `pop(0)` khi vượt 5 phần tử: phải tự kiểm tra độ dài và dịch mảng; dù kích thước nhỏ nhưng không tự nhiên bằng `deque(maxlen=5)`. |
| Tính tiền theo bậc (FR-08) | Đệ quy trên `list` các bộ `(hạn_mức, đơn_giá)` (`BANG_GIA`) | `tien_sac`: $O(b)$ với $b$ là số bậc giá | Giải quyết tự nhiên bài toán chia phần `kwh` còn lại cho các bậc kế tiếp mà không dùng vòng lặp, comprehension hay hàm gộp theo đúng ràng buộc FR-08. | Vòng lặp `for`/`while` hoặc `sum(...)`: nhanh và dễ viết nhưng bị cấm bởi yêu cầu FR-08. |

## 2. Độ phức tạp các phương thức

| Phương thức | Big-O (xấu nhất) | Lý do (một câu) |
|---|---|---|
| LinkedQueue.enqueue | $O(1)$ | Chỉ tạo một `Node` mới, gắn vào `self.tail.next` và cập nhật con trỏ `self.tail` cùng `_size`. |
| LinkedQueue.dequeue | $O(1)$ | Chỉ đọc giá trị ở `self.head`, dịch `self.head = self.head.next` (và đặt `tail = None` nếu rỗng). |
| LinkedQueue.roi_hang | $O(n)$ | Trường hợp xấu nhất phải duyệt qua toàn bộ $n$ node từ `head` tới `tail` để tìm `value`. |
| LichSac.huy_lich | $O(n)$ | Phải tìm vị trí biển số trong `ds_lich` (`index`) và dời các phần tử phía sau khi `pop(vi_tri)`. |
| LichSac.hoan_tac (thao tác huỷ) | $O(n)$ | Gọi `self.ds_lich.insert(vi_tri, bien_so)` cần dịch tối đa $n$ phần tử sang phải nếu chèn ở đầu. |
| TramSac.xe_den | $O(n)$ | Phải duyệt qua hai hàng chờ để kiểm tra trùng biển số trước khi `enqueue` với độ phức tạp $O(1)$. |
| TramSac.goi_xe | $O(1)$ | Chỉ kiểm tra rỗng, `dequeue` ở đầu một trong hai hàng và `append` vào `gan_day` (tối đa 5 phần tử). |

## 3. Số đo hiệu năng (chức năng 10 trên máy của bạn)

```text
n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)
20000 | 25.0 | 2.2 | 0.4
40000 | 120.5 | 4.2 | 0.9
80000 | 504.8 | 8.8 | 1.7
```

Nhận xét: khi $n$ gấp đôi (20.000 → 40.000 → 80.000), thời gian của `list.pop(0)` tăng khoảng 4–4,8 lần (25,0 ms → 120,5 ms → 504,8 ms) vì mỗi lần `pop(0)` tốn $O(n)$ nên lấy hết $n$ phần tử tốn $O(n^2)$. Ngược lại, `LinkedQueue` tăng gần như tuyến tính đúng 2 lần (2,2 ms → 4,2 ms → 8,8 ms) và `deque` cũng tăng khoảng 2 lần (0,4 ms → 0,9 ms → 1,7 ms) do cả hai đều lấy đầu hàng trong $O(1)$ nên tổng thời gian là $O(n)$. `deque` nhanh hơn `LinkedQueue` vì được cài đặt bằng ngôn ngữ C với các khối mảng liên tiếp, giảm chi phí cấp phát đối tượng `Node` trong Python. Kết luận: tuyệt đối không dùng `list.pop(0)` cho hàng đợi; trong phạm vi đề bài VoltGo dùng `LinkedQueue` (đáp ứng C-02) là hợp lý, còn trong thực tế sản xuất nên dùng `collections.deque`.

## 4. Phân tích mã do AI sinh (ai_thong_ke.py)

| Hàm | Đúng/Sai với yêu cầu | Big-O | Giải thích |
|---|---|---|---|
| ai_tong_kwh | Đúng | $O(n)$ | Duyệt một lượt qua toàn bộ $n$ phiên trong `ds_phien` để cộng dồn `phien["kwh"]`, trả về `0` khi danh sách rỗng. |
| ai_bo_phien_xong | Sai | $O(n^2)$ | Vừa duyệt `for phien in ds_phien` vừa gọi `ds_phien.remove(phien)` làm thay đổi danh sách đầu vào (vi phạm yêu cầu) và bỏ sót phần tử khi có hai phiên `"xong"` đứng liền nhau; mỗi lần `remove` còn tốn $O(n)$. |
| ai_dem_luot | Đúng kết quả nhưng kém hiệu quả | $O(n^2)$ | Mỗi lần lặp đều tạo list mới `[cap[0] for cap in ket_qua]` rồi tìm tuyến tính, đồng thời gọi `ds_bien_so.count(bs)` ($O(n)$) cho mỗi biển số khác nhau nên tổng thời gian đạt $O(n^2)$. |
