"""Phần 1 (AI-0): bộ kiểm thử tự viết cho LinkedQueue, LinkedStack và LichSac.

Chỉ dùng assert và try/except (không dùng pytest.raises).
"""
from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac


def test_queue_rong_va_ngoai_le():
    q = LinkedQueue()
    assert q.is_empty() is True
    assert q.size() == 0
    assert q.to_list() == []
    assert q.roi_hang("A") is False

    # Dequeue trên hàng rỗng phải báo IndexError("hàng đợi rỗng")
    da_bao_loi = False
    try:
        q.dequeue()
    except IndexError as exc:
        da_bao_loi = "hàng đợi rỗng" in str(exc)
    assert da_bao_loi is True

    # Peek trên hàng rỗng phải báo IndexError
    da_bao_loi_peek = False
    try:
        q.peek()
    except IndexError:
        da_bao_loi_peek = True
    assert da_bao_loi_peek is True


def test_queue_mot_phan_tu_va_lay_het_roi_them_lai():
    q = LinkedQueue()
    q.enqueue("A")
    assert q.is_empty() is False
    assert q.size() == 1
    assert q.peek() == "A"
    assert q.head is q.tail

    # Lấy phần tử cuối: head và tail đều phải về None
    assert q.dequeue() == "A"
    assert q.is_empty() is True
    assert q.size() == 0
    assert q.head is None
    assert q.tail is None
    assert q.to_list() == []

    # Thêm lại sau khi đã lấy hết
    q.enqueue("B")
    q.enqueue("C")
    assert q.size() == 2
    assert q.peek() == "B"
    assert q.to_list() == ["B", "C"]
    assert q.dequeue() == "B"
    assert q.dequeue() == "C"
    assert q.head is None and q.tail is None


def test_queue_roi_hang_cac_vi_tri_bien():
    # Rời hàng khi chỉ có 1 phần tử duy nhất
    q1 = LinkedQueue()
    q1.enqueue("X")
    assert q1.roi_hang("X") is True
    assert q1.is_empty() is True
    assert q1.size() == 0
    assert q1.head is None and q1.tail is None
    q1.enqueue("Y")
    assert q1.to_list() == ["Y"]
    assert q1.dequeue() == "Y"

    # Rời hàng ở đầu, giữa, cuối và phần tử không tồn tại
    q2 = LinkedQueue()
    for x in ["A", "B", "C", "D"]:
        q2.enqueue(x)
    assert q2.roi_hang("A") is True          # ở đầu
    assert q2.to_list() == ["B", "C", "D"]
    assert q2.size() == 3
    assert q2.peek() == "B"

    assert q2.roi_hang("D") is True          # ở cuối -> tail phải cập nhật về C
    assert q2.to_list() == ["B", "C"]
    assert q2.size() == 2
    assert q2.tail.value == "C"
    q2.enqueue("E")                          # enqueue sau khi xoá cuối phải hoạt động đúng
    assert q2.to_list() == ["B", "C", "E"]

    assert q2.roi_hang("C") is True          # ở giữa
    assert q2.to_list() == ["B", "E"]
    assert q2.roi_hang("Z") is False         # không có trong hàng
    assert q2.to_list() == ["B", "E"]
    assert q2.size() == 2

    # Chỉ bỏ node đầu tiên khi có giá trị trùng
    q3 = LinkedQueue()
    for x in ["A", "B", "A"]:
        q3.enqueue(x)
    assert q3.roi_hang("A") is True
    assert q3.to_list() == ["B", "A"]
    assert q3.size() == 2


def test_stack_rong_clear_va_ngoai_le():
    s = LinkedStack()
    assert s.is_empty() is True
    assert s.size() == 0

    for ham in (s.pop, s.peek):
        da_bao_loi = False
        try:
            ham()
        except IndexError as exc:
            da_bao_loi = "ngăn xếp rỗng" in str(exc)
        assert da_bao_loi is True

    s.push(10)
    assert s.size() == 1
    assert s.peek() == 10
    assert s.pop() == 10
    assert s.is_empty() is True
    assert s.size() == 0

    # Kiểm tra clear và push lại
    s.push(1)
    s.push(2)
    s.clear()
    assert s.is_empty() is True
    assert s.size() == 0
    assert s.head is None
    s.push(99)
    assert s.peek() == 99
    assert s.pop() == 99


def test_lich_sac_rong_va_trung_lap():
    lich = LichSac()
    assert lich.hoan_tac() is None
    assert lich.lam_lai() is None
    assert lich.huy_lich("51K-111.11") is False

    lich.dat_lich("51K-111.11")
    # Đặt trùng phải báo ValueError và không làm thay đổi danh sách hay lịch sử
    da_bao_loi = False
    try:
        lich.dat_lich("51K-111.11")
    except ValueError as exc:
        da_bao_loi = "Xe đã có lịch sạc" in str(exc)
    assert da_bao_loi is True
    assert lich.ds_lich == ["51K-111.11"]
    assert lich.hoan_tac() == "51K-111.11"
    assert lich.ds_lich == []
    assert lich.hoan_tac() is None


def test_lich_sac_huy_giua_cuoi_hoan_tac_lam_lai():
    lich = LichSac()
    lich.dat_lich("51K-111.11")
    lich.dat_lich("51K-222.22")
    lich.dat_lich("51K-333.33")

    # Huỷ ở giữa (vị trí 1) và hoàn tác -> phải trả về đúng vị trí cũ
    assert lich.huy_lich("51K-222.22") is True
    assert lich.ds_lich == ["51K-111.11", "51K-333.33"]
    assert lich.hoan_tac() == "51K-222.22"
    assert lich.ds_lich == ["51K-111.11", "51K-222.22", "51K-333.33"]

    # Làm lại thao tác huỷ, rồi hoàn tác lại để kiểm tra _lich_su được ghi lại
    assert lich.lam_lai() == "51K-222.22"
    assert lich.ds_lich == ["51K-111.11", "51K-333.33"]
    assert lich.hoan_tac() == "51K-222.22"
    assert lich.ds_lich == ["51K-111.11", "51K-222.22", "51K-333.33"]


def test_lich_sac_thao_tac_moi_xoa_lam_lai():
    lich = LichSac()
    lich.dat_lich("51K-111.11")
    lich.dat_lich("51K-222.22")
    assert lich.hoan_tac() == "51K-222.22"

    # Thao tác thất bại (huỷ xe không có / đặt xe đã có) không làm mất _lam_lai
    assert lich.huy_lich("51K-999.99") is False
    da_bao_loi = False
    try:
        lich.dat_lich("51K-111.11")
    except ValueError:
        da_bao_loi = True
    assert da_bao_loi is True
    assert lich.lam_lai() == "51K-222.22"

    # Hoàn tác rồi thực hiện thao tác mới thành công -> mất danh sách làm lại
    assert lich.hoan_tac() == "51K-222.22"
    lich.dat_lich("51K-333.33")
    assert lich.ds_lich == ["51K-111.11", "51K-333.33"]
    assert lich.lam_lai() is None

    # Kiểm tra huỷ rồi thao tác huỷ mới cũng xoá _lam_lai
    assert lich.hoan_tac() == "51K-333.33"
    assert lich.huy_lich("51K-111.11") is True
    assert lich.ds_lich == []
    assert lich.lam_lai() is None
