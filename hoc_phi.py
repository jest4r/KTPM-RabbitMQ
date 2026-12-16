"""Subscriber Học phí: cộng số tín chỉ x đơn giá, in tổng tiền.

  --khong-chong-trung  không kiểm tra mã thông báo (câu 5, cách làm SAI)
  --tam                dùng hàng đợi tạm (câu 3, cách làm SAI)
  --chung              đọc hàng đợi chung (câu 2)
"""
import sys

from common import chay_subscriber, doc, ghi

DON_GIA = 400_000  # đồng / tín chỉ
FILE = "hoc_phi.json"
CHONG_TRUNG = "--khong-chong-trung" not in sys.argv


def tien(so):
    return f"{so:,}".replace(",", ".") + "đ"


def xu_ly(tb):
    # tổng tiền và các mã đã xử lý nằm chung một file nên luôn được ghi cùng lúc
    du_lieu = doc(FILE, {"tong_tien": {}, "da_xu_ly": []})
    ma, sv = tb["ma_tb"], tb["ma_sv"]
    if CHONG_TRUNG and ma in du_lieu["da_xu_ly"]:
        print(f"[Học phí] Bỏ qua thông báo trùng {ma[:8]}, tổng của {sv} vẫn là "
              f"{tien(du_lieu['tong_tien'][sv])}", flush=True)
        return
    them = tb["so_tc"] * DON_GIA
    du_lieu["tong_tien"][sv] = du_lieu["tong_tien"].get(sv, 0) + them
    du_lieu["da_xu_ly"].append(ma)
    ghi(FILE, du_lieu)
    print(f"[Học phí] {ma[:8]}: {sv} {tb['ma_mon']} {tb['so_tc']} TC = +{tien(them)}, "
          f"tổng {tien(du_lieu['tong_tien'][sv])}", flush=True)


if __name__ == "__main__":
    chay_subscriber("Học phí", "q.hoc_phi", xu_ly,
                    chung="--chung" in sys.argv, tam="--tam" in sys.argv)
