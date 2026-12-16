"""Subscriber Email. (Không đặt tên email.py vì trùng thư viện chuẩn của Python.)"""
import sys

from common import chay_subscriber


def xu_ly(tb):
    print(f"[Email] Đã gửi email cho {tb['ma_sv']}: đăng ký thành công môn "
          f"{tb['ma_mon']} (thông báo {tb['ma_tb'][:8]})", flush=True)


if __name__ == "__main__":
    chay_subscriber("Email", "q.email", xu_ly, chung="--chung" in sys.argv)
