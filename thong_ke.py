"""Subscriber thêm sau (câu 4): thống kê sĩ số từng môn. Không sửa dang_ky.py."""
from common import chay_subscriber, doc, ghi

FILE = "thong_ke.json"


def xu_ly(tb):
    mon = doc(FILE, {})
    ds = mon.setdefault(tb["ma_mon"], [])
    if tb["ma_sv"] not in ds:  # đếm sinh viên, không đếm số message
        ds.append(tb["ma_sv"])
        ghi(FILE, mon)
    si_so = ", ".join(f"{ma}: {len(sv)}" for ma, sv in sorted(mon.items()))
    print(f"[Thống kê] sĩ số -> {si_so}", flush=True)


if __name__ == "__main__":
    chay_subscriber("Thống kê", "q.thong_ke", xu_ly)
