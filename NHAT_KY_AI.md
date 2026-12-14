# NHẬT KÝ DÙNG AI – MINI PROJECT VOLTGO STATION

> Lưu ý: Phần 1 (`ctdl.py`, `lich_sac.py`, `test_cua_toi.py`) thực hiện theo mức **AI-0** (không dùng AI). Chỉ sử dụng AI hỗ trợ ở Phần 2 (FR-05 – FR-11).

## 1. Các cuộc trò chuyện với AI (Phần 2)

| STT | Công cụ | Link chia sẻ | Dùng cho mục nào |
|---|---|---|---|
| 1 | Antigravity (Gemini) | [Dán link/export cuộc trò chuyện khi nộp bài] | Hỗ trợ thiết kế & kiểm tra Phần 2 (`tram_sac.py`, `tien_sac.py`, `do_hieu_nang.py`, `main.py`, phản biện `ai_thong_ke.py`) |

## 2. Giữ – sửa – loại bỏ (ai_thong_ke.py)

| Hàm | Quyết định (giữ / sửa / loại bỏ) | Dữ liệu thử chứng minh | Lý do |
|---|---|---|---|
| ai_tong_kwh | **Giữ** | `ds = [{"bien_so": "51K-111.11", "kwh": 10, "trang_thai": "xong"}, {"bien_so": "51K-222.22", "kwh": 25, "trang_thai": "dang_sac"}]` → `35`; `ds = []` → `0` | Trả về đúng tổng kWh, xử lý đúng danh sách rỗng, không làm biến đổi đầu vào và đạt độ phức tạp $O(n)$. |
| ai_bo_phien_xong | **Sửa** (thành `bo_phien_xong`) | `ds = [{"bien_so": "51K-111.11", "kwh": 10, "trang_thai": "xong"}, {"bien_so": "51K-222.22", "kwh": 15, "trang_thai": "xong"}, {"bien_so": "51K-333.33", "kwh": 20, "trang_thai": "dang_sac"}]` → `ai_bo_phien_xong` trả về cả `51K-222.22` (còn `"xong"`) và xoá mất `51K-111.11` khỏi `ds` gốc. | Sửa `ds_phien` trực tiếp khi đang duyệt bằng `remove` khiến chỉ số bị trượt, bỏ sót phiên `"xong"` liền kề và làm biến dạng dữ liệu gốc; chi phí $O(n^2)$. Bản sửa `bo_phien_xong` lọc sang list mới trong $O(n)$. |
| ai_dem_luot | **Loại bỏ** | Thử với $n = 1000, 2000, 4000$ biển số khác nhau: thời gian chạy đo được lần lượt là `16.6 ms`, `63.7 ms` (~3,8x), `269.2 ms` (~4,2x). | Dù kết quả trên mảng nhỏ đúng (`[("51K-111.11", 2), ("30A-222.22", 1)]`), hàm có độ phức tạp $O(n^2)$ do tạo list comprehension `[cap[0] for cap in ket_qua]` ở mọi vòng lặp và gọi `ds_bien_so.count(bs)` lặp đi lặp lại; hiện tại menu cũng không sử dụng hàm này nên loại bỏ để tránh gây chậm hệ thống khi dữ liệu lớn. |

## 3. Mã AI viết cho bạn ở Phần 2: một chỗ AI viết sai hoặc chưa đủ và cách bạn phát hiện

- **Tình huống (trong `TramSac.xe_den` – FR-05):** Khi viết hàm kiểm tra phần trăm pin hợp lệ (số nguyên từ 0 đến 100), cách viết thông thường hay dùng là:
  ```python
  pin = int(pin_text)
  if not (0 <= pin <= 100):
      raise ValueError("Pin phải là số nguyên từ 0 đến 100")
  ```
- **Chỗ chưa đủ / lỗi tiềm ẩn:** Nếu `pin_text` nhận vào là giá trị `bool` (`True`/`False`) hoặc số thực (`15.5`), hàm `int(True)` trả về `1` và `int(15.5)` tự động cắt phần thập phân thành `15` mà không báo lỗi, dù `True` và `15.5` không phải số nguyên hợp lệ theo yêu cầu ("Pin phải là số nguyên từ 0 đến 100"). Ngoài ra trong `goi_xe`, nếu kiểm tra `self._lien_tiep == TOI_DA_UU_TIEN_LIEN_TIEP` thay vì `>=`, khi hàng thường rỗng làm xe ưu tiên được gọi lần thứ 4 (`_lien_tiep = 4`), lần sau có xe thường sẽ bị kẹt không nhường lượt nữa.
- **Dữ liệu thử làm lộ lỗi:**
  1. `tram.xe_den("51K-123.45", True)` hoặc `tram.xe_den("51K-123.45", 15.5)` hoặc `tram.xe_den("51K-123.45", "15.5")`.
  2. Chuỗi gọi xe: thêm 4 xe ưu tiên `U1..U4` (hàng thường rỗng), gọi 4 lần (`_lien_tiep` thành 4), sau đó thêm `U5` và `T1` rồi gọi xe (xe tiếp theo phải nhường cho `T1`).
- **Cách sửa:** Tách rõ nhánh kiểm tra kiểu trong `xe_den`: từ chối `bool` (`isinstance(pin_text, bool)`), chỉ chấp nhận `int` thuần hoặc `str` ép `int(pin_text.strip())` thành công, và dùng `self._lien_tiep >= TOI_DA_UU_TIEN_LIEN_TIEP` trong `goi_xe`.
