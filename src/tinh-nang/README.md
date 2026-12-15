# Phần nâng cao (Bonus +6đ) · Tính năng hỗ trợ CVAT — Nhóm ChillCungAi

- Mã nhóm: `CHILLCUNGAI`
- Phụ trách: **Nguyễn Quốc Thắng** (`2A202603158` · P2)

## `track_health.py` — Kiểm sức khỏe track nhãn (hiện thực tính năng #1–#4 trong `ket-qua/cvat_features.md`)

Chỉ đọc `labels.csv`, `support.csv`, `ego.json` (đúng thứ người gán nhãn thấy trong CVAT, không cần dự đoán) và cảnh báo theo từng track:

| Mã | Điều kiện cảnh báo | Gợi ý cho người gán nhãn |
| --- | --- | --- |
| `SIZE` | `l`, `w` hoặc `h` đổi quá 1,3 lần giữa hai frame liền kề cùng track | Kiểm hộp có bị kéo nhầm / dính vật khác |
| `YAW` | `yaw` đổi quá 90° giữa hai frame liền kề (thường lật 180°) | Kiểm mũi xe, đảo hướng hộp |
| `EMPTY` | Hộp nhãn có 0 điểm LiDAR | Hộp lệch khỏi vật hoặc nhãn ma |
| `BREAK` | Track kết thúc, track cùng class bắt đầu cách ≤ 3 frame và ≤ 3 m (đã bù chuyển động xe thu; nhân đôi ngưỡng nếu qua khoảng đứt ego) | Gợi ý nối track / nghi đổi ID nhãn |

Kết quả đo: số cảnh báo, **tỉ lệ hộp cần xem** (hộp bị cảnh báo / tổng hộp) so với rà thủ công toàn bộ, và tỉ lệ episode `size/yaw/id` phía nhãn của `evalkit` có cảnh báo cùng track trong ±2 frame.

## Cách chạy (≤ 5 dòng)

```sh
python check_setup.py                                        # phải in "Sẵn sàng."
python src/tinh-nang/track_health.py                         # bảng tóm tắt 5 sequence + con số tác dụng
python src/tinh-nang/track_health.py --seq sequence_01 --list   # demo: từng cảnh báo của 1 sequence
```

Đã chạy thử trên gói dữ liệu giả có cài sẵn lỗi (1 hộp nhảy kích thước, 1 lật yaw, 1 hộp 0 điểm, 1 track đứt 1 frame) cho mỗi sequence: bắt đủ cả 4 loại, khoảng cách nối track sau bù ego = 0,00 m.

## Công cụ phụ trợ T4/T6: `check_triage.py`

```sh
python src/tinh-nang/check_triage.py p1.json p2.json p3.json p4.json --merge ket-qua/triage.json
```

Kiểm đủ 40/40 theo `sample40.json`, báo mục trùng / thừa / mã sai / evidence không có số, in bảng đếm nguyên nhân × loại episode cho P4 và cảnh báo khi một loại lỗi bị gán cùng một mã (nguy cơ bị trừ điểm "gán hàng loạt").

## Lưu ý

- Chỉ dùng chuẩn Python + `numpy` và API `evalkit` có sẵn.
- `.gitignore` chặn `*.json`, `*.csv` toàn cục: **không commit** tệp `--out` hay dữ liệu đầu ra; chỉ commit mã `.py` và `.md`.
- Chạy công cụ trên máy nhóm; chỉ đưa **số tổng hợp** vào slide/báo cáo, không chụp màn hình dữ liệu (xem `RULES.md`).
