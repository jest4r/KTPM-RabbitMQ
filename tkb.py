"""Subscriber Thời khóa biểu: thêm môn, in danh sách môn của sinh viên."""
import sys

from common import chay_subscriber, doc, ghi

FILE = "tkb.json"


def xu_ly(tb):
    tkb = doc(FILE, {})
    ds = tkb.setdefault(tb["ma_sv"], [])
    if tb["ma_mon"] not in ds:  # thêm lại môn đã có thì không đổi gì
        ds.append(tb["ma_mon"])
        ghi(FILE, tkb)
    print(f"[TKB] {tb['ma_sv']} có {len(ds)} môn: {', '.join(ds)}", flush=True)


if __name__ == "__main__":
    chay_subscriber("TKB", "q.tkb", xu_ly, chung="--chung" in sys.argv)
