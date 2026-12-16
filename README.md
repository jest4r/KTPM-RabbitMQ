# Bài tập Publisher–Subscriber: thông báo đăng ký môn (RabbitMQ, Python)

```
Đăng ký ──► exchange "dang_ky" (fanout) ──► q.email    ──► email_sv.py
                                        ──► q.hoc_phi  ──► hoc_phi.py
                                        ──► q.tkb      ──► tkb.py
                                        ──► q.thong_ke ──► thong_ke.py
```

## Chuẩn bị (PowerShell)

Mở Docker Desktop. Container `rabbit` đã được tạo sẵn, lần sau chỉ cần:

```powershell
docker start rabbit
```

Máy khác thì tạo mới:

```powershell
docker run -d --name rabbit -p 5672:5672 -p 15672:15672 rabbitmq:4-management
```

```powershell
python -m pip install -r requirements.txt
```

Trang quản trị: http://localhost:15672 (guest / guest).

## Chạy từng thí nghiệm (để chụp ảnh)

```powershell
python chay_thi_nghiem.py 1
```

Đổi số `1` thành `2`, `3`, `4`, `5`. Mỗi lần chạy sẽ **xóa hàng đợi và dữ liệu cũ** của bài tập.
Câu 3 và 4 in khá dài, thu nhỏ chữ terminal (Ctrl và dấu trừ) để vừa một ảnh.

## Chạy tay (mỗi chương trình một cửa sổ)

```powershell
python email_sv.py
```

```powershell
python hoc_phi.py
```

```powershell
python tkb.py
```

```powershell
python dang_ky.py gui SV001 INT3105 3
```

Lệnh khác: `dang_ky.py demo 5`, `lich-su`, `gui-lai cuoi`, `gui-lai tat-ca`, và `reset.py`.

| Tùy chọn | Dùng cho |
|---|---|
| `--chung` (email_sv, hoc_phi, tkb) | Câu 2: đọc chung một hàng đợi |
| `hoc_phi.py --tam` | Câu 3: hàng đợi tạm (cách sai) |
| `hoc_phi.py --khong-chong-trung` | Câu 5: không chống trùng (cách sai) |

Thư mục `ket_qua/` chứa output của lần chạy thử. Mã thông báo sẽ khác ở mỗi lần chạy.
