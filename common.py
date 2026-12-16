"""Phần dùng chung: kết nối RabbitMQ, vòng lặp nhận tin, đọc/ghi dữ liệu."""
import json
import os
import sys
from pathlib import Path

import pika

sys.stdout.reconfigure(encoding="utf-8")  # để console Windows in được tiếng Việt

EXCHANGE = "dang_ky"
HANG_DOI_CHUNG = "q.chung"  # chỉ dùng cho thí nghiệm câu 2
DATA = Path(__file__).parent / "data"


def ket_noi():
    conn = pika.BlockingConnection(
        pika.ConnectionParameters(host=os.getenv("RABBIT_HOST", "localhost"))
    )
    kenh = conn.channel()
    # fanout: chép mỗi message vào MỌI hàng đợi đang gắn (bind) với exchange
    kenh.exchange_declare(exchange=EXCHANGE, exchange_type="fanout", durable=True)
    return conn, kenh


def chay_subscriber(ten, hang_doi, xu_ly, chung=False, tam=False):
    """Gắn một hàng đợi vào exchange rồi nhận thông báo cho tới khi bị tắt.

    chung: cả 3 chương trình đọc chung một hàng đợi (câu 2)
    tam:   hàng đợi tạm, bị xóa khi chương trình tắt (câu 3, cách làm SAI)
    """
    conn, kenh = ket_noi()
    if tam:
        hang_doi = kenh.queue_declare(queue="", exclusive=True).method.queue
    else:
        hang_doi = HANG_DOI_CHUNG if chung else hang_doi
        kenh.queue_declare(queue=hang_doi, durable=True)  # còn nguyên khi tắt/khởi động lại
    kenh.queue_bind(exchange=EXCHANGE, queue=hang_doi)
    kenh.basic_qos(prefetch_count=1)

    def nhan(ch, method, properties, body):
        xu_ly(json.loads(body))
        ch.basic_ack(delivery_tag=method.delivery_tag)  # ack thủ công, sau khi xử lý xong

    kenh.basic_consume(queue=hang_doi, on_message_callback=nhan)
    print(f"[{ten}] đang chờ thông báo ở hàng đợi '{hang_doi}' (Ctrl+C để tắt)", flush=True)
    try:
        kenh.start_consuming()
    except KeyboardInterrupt:
        kenh.stop_consuming()
    conn.close()


def doc(ten_file, mac_dinh):
    duong_dan = DATA / ten_file
    if duong_dan.exists():
        return json.loads(duong_dan.read_text(encoding="utf-8"))
    return mac_dinh


def ghi(ten_file, du_lieu):
    DATA.mkdir(exist_ok=True)
    tam = DATA / (ten_file + ".tmp")
    tam.write_text(json.dumps(du_lieu, ensure_ascii=False, indent=2), encoding="utf-8")
    os.replace(tam, DATA / ten_file)  # ghi nguyên tử: không bao giờ còn file dở dang
