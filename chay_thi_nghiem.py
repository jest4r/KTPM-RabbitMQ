"""Chạy thí nghiệm cho một câu hỏi trong một cửa sổ, để chụp màn hình.

  python chay_thi_nghiem.py 1      (1..5)

Mỗi lần chạy đều XÓA hàng đợi và dữ liệu cũ của bài tập.
"""
import subprocess
import sys
import threading
import time
from pathlib import Path

from common import ket_noi

GOC = Path(__file__).parent


def lenh(*args):
    return [sys.executable, "-u", str(GOC / args[0]), *args[1:]]


class ChuongTrinh:
    """Một subscriber chạy nền, output của nó được in ra cửa sổ này."""

    def __init__(self, *args):
        self.p = subprocess.Popen(lenh(*args), stdout=subprocess.PIPE,
                                  stderr=subprocess.STDOUT, encoding="utf-8")
        san_sang = threading.Event()

        def doc_output():
            for dong in self.p.stdout:
                print(dong, end="", flush=True)
                if "đang chờ" in dong:
                    san_sang.set()

        self.luong = threading.Thread(target=doc_output, daemon=True)
        self.luong.start()
        if not san_sang.wait(10):
            sys.exit(f"{args[0]} không khởi động được (RabbitMQ đã chạy chưa?)")

    def tat(self):
        self.p.terminate()
        self.p.wait()
        self.luong.join()
        time.sleep(1)


def chay(*args):
    subprocess.run(lenh(*args), check=True)


def dang_ky(*args):
    print(f"$ python dang_ky.py {' '.join(args)}", flush=True)
    chay("dang_ky.py", *args)
    time.sleep(1.5)  # chờ subscriber xử lý xong


def rabbitmqctl(*args):
    print(f"$ rabbitmqctl {' '.join(args)}", flush=True)
    subprocess.run(["docker", "exec", "rabbit", "rabbitmqctl", "--quiet", *args], check=True)


def tieu_de(chu):
    print(f"\n=== {chu} ===", flush=True)


def xoa():
    subprocess.run(lenh("reset.py"), check=True, stdout=subprocess.DEVNULL)


def tat_ca(ds):
    for ct in ds:
        ct.tat()


def cau1():
    tieu_de("Câu 1: mỗi chương trình một hàng đợi riêng, đăng ký 1 môn")
    xoa()
    ds = [ChuongTrinh(f) for f in ("email_sv.py", "hoc_phi.py", "tkb.py")]
    dang_ky("gui", "SV001", "INT3105", "3")
    tat_ca(ds)


def cau2():
    tieu_de("Câu 2: cả 3 cùng đọc MỘT hàng đợi, đăng ký 6 môn")
    xoa()
    ds = [ChuongTrinh(f, "--chung") for f in ("email_sv.py", "hoc_phi.py", "tkb.py")]
    rabbitmqctl("list_queues", "name", "messages", "consumers")
    dang_ky("demo", "6")
    tat_ca(ds)


def cau3():
    for chu, co in (("SAI: hàng đợi tạm", ["--tam"]), ("SỬA: hàng đợi durable", [])):
        tieu_de(f"Câu 3 - {chu}")
        xoa()
        hp = ChuongTrinh("hoc_phi.py", *co)
        print(">>> TẮT Học phí", flush=True)
        hp.tat()
        dang_ky("demo", "5")
        rabbitmqctl("list_queues", "name", "messages", "consumers")
        if co:
            print("(không có dòng nào: hàng đợi tạm đã bị xóa khi Học phí tắt)", flush=True)
        print(">>> BẬT lại Học phí", flush=True)
        hp = ChuongTrinh("hoc_phi.py", *co)
        time.sleep(2)
        hp.tat()


def cau4():
    tieu_de("Câu 4: thêm chương trình Thống kê, không sửa dang_ky.py")
    xoa()
    ds = [ChuongTrinh(f) for f in ("email_sv.py", "hoc_phi.py", "tkb.py")]
    dang_ky("gui", "SV001", "INT3105", "3")
    dang_ky("gui", "SV002", "INT3105", "3")
    print(">>> BẬT thêm Thống kê", flush=True)
    ds.append(ChuongTrinh("thong_ke.py"))
    dang_ky("gui", "SV003", "INT3105", "3")
    rabbitmqctl("list_bindings", "source_name", "destination_name")
    print(">>> Gửi lại thông báo cũ để Thống kê đếm đủ", flush=True)
    dang_ky("gui-lai", "tat-ca")
    tat_ca(ds)


def cau5():
    for chu, co in (("SAI: không chống trùng", ["--khong-chong-trung"]),
                    ("SỬA: nhớ mã thông báo đã xử lý", [])):
        tieu_de(f"Câu 5 - {chu}")
        xoa()
        hp = ChuongTrinh("hoc_phi.py", *co)
        dang_ky("gui", "SV001", "INT3105", "3")
        dang_ky("gui-lai", "cuoi")
        hp.tat()


if __name__ == "__main__":
    cac_cau = {"1": cau1, "2": cau2, "3": cau3, "4": cau4, "5": cau5}
    if len(sys.argv) != 2 or sys.argv[1] not in cac_cau:
        sys.exit(__doc__)
    ket_noi()[0].close()  # báo lỗi sớm nếu RabbitMQ chưa chạy
    cac_cau[sys.argv[1]]()
