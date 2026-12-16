"""Xóa exchange, hàng đợi và dữ liệu của bài tập để làm thí nghiệm từ đầu."""
import shutil

from common import DATA, EXCHANGE, HANG_DOI_CHUNG, ket_noi

conn, kenh = ket_noi()
for q in ["q.email", "q.hoc_phi", "q.tkb", "q.thong_ke", HANG_DOI_CHUNG]:
    kenh.queue_delete(queue=q)
kenh.exchange_delete(exchange=EXCHANGE)
conn.close()
shutil.rmtree(DATA, ignore_errors=True)
print("Đã xóa hàng đợi và dữ liệu cũ.")
