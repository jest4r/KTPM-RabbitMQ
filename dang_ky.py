"""Publisher: gửi thông báo đăng ký môn, gửi lại được thông báo cũ.

  python dang_ky.py gui SV001 INT3105 3   đăng ký một môn
  python dang_ky.py demo 5                đăng ký nhanh 5 môn cho SV001
  python dang_ky.py lich-su               xem các thông báo đã gửi
  python dang_ky.py gui-lai cuoi          gửi lại thông báo cuối
  python dang_ky.py gui-lai 3fa9          gửi lại theo mấy ký tự đầu của mã
  python dang_ky.py gui-lai tat-ca        gửi lại toàn bộ
"""
import json
import sys
import uuid

import pika

from common import DATA, EXCHANGE, ket_noi

LICH_SU = DATA / "lich_su.jsonl"
MON_MAU = [("INT3105", 3), ("INT2204", 3), ("MAT1041", 4),
           ("PHY1100", 3), ("INT2211", 4), ("POL1001", 2)]


def gui(danh_sach, nhan="Đã gửi"):
    conn, kenh = ket_noi()
    kenh.confirm_delivery()  # broker xác nhận đã nhận message
    for tb in danh_sach:
        kenh.basic_publish(
            exchange=EXCHANGE,
            routing_key="",
            body=json.dumps(tb, ensure_ascii=False).encode("utf-8"),
            properties=pika.BasicProperties(
                delivery_mode=pika.DeliveryMode.Persistent,  # lưu xuống đĩa
                message_id=tb["ma_tb"],
                content_type="application/json",
            ),
        )
        print(f"[Đăng ký] {nhan} {tb['ma_tb'][:8]}: {tb['ma_sv']} đăng ký "
              f"{tb['ma_mon']} ({tb['so_tc']} TC)")
    conn.close()


def tao(ma_sv, ma_mon, so_tc):
    return {"ma_tb": str(uuid.uuid4()), "ma_sv": ma_sv, "ma_mon": ma_mon, "so_tc": so_tc}


def luu(danh_sach):
    DATA.mkdir(exist_ok=True)
    with LICH_SU.open("a", encoding="utf-8") as f:
        for tb in danh_sach:
            f.write(json.dumps(tb, ensure_ascii=False) + "\n")


def lich_su():
    if not LICH_SU.exists():
        return []
    return [json.loads(dong) for dong in LICH_SU.read_text(encoding="utf-8").splitlines()]


def main(args):
    if len(args) == 4 and args[0] == "gui":
        moi = [tao(args[1], args[2], int(args[3]))]
        luu(moi)
        gui(moi)
    elif len(args) == 2 and args[0] == "demo":
        moi = [tao("SV001", *MON_MAU[i % len(MON_MAU)]) for i in range(int(args[1]))]
        luu(moi)
        gui(moi)
    elif args == ["lich-su"]:
        for tb in lich_su():
            print(tb["ma_tb"][:8], tb["ma_sv"], tb["ma_mon"], tb["so_tc"])
    elif len(args) == 2 and args[0] == "gui-lai":
        cu, ma = lich_su(), args[1]
        if ma == "tat-ca":
            chon = cu
        elif ma == "cuoi":
            chon = cu[-1:]
        else:
            chon = [tb for tb in cu if tb["ma_tb"].startswith(ma)]
        if not chon:
            sys.exit("Không tìm thấy thông báo nào.")
        gui(chon, nhan="GỬI LẠI")
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
