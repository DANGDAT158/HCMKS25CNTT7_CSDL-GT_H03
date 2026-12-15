"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục petjoy: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_thu_cung_cuoi_hang():
    # HOAN_THIEN
    q = LinkedQueue()

    q.enqueue("PET01")
    q.enqueue("PET02")
    q.enqueue("PET03")

    assert q.roi_hang("PET03") is True
    assert q.to_list() == ["PET01", "PET02"]
    assert q.size() == 2
    assert q.tail.value == "PET02"
    assert q.tail.next is None


def test_roi_thu_cung_dau_hang():
    # HOAN_THIEN
    q = LinkedQueue()

    q.enqueue("PET01")
    q.enqueue("PET02")
    q.enqueue("PET03")

    assert q.roi_hang("PET01") is True
    assert q.to_list() == ["PET02", "PET03"]
    assert q.size() == 2
    assert q.head.value == "PET02"
    assert q.peek() == "PET02"
