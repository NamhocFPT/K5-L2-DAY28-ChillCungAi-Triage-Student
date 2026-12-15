# Cắt lát — Nhóm ChillCungAi

- Mã nhóm: `CHILLCUNGAI`
- Phụ trách chính: **Đỗ Hoàng Anh** (`2A202603187` · P1 — Trưởng đánh giá)

Mỗi ô recall ghi cả tỉ lệ và tử số / mẫu số, ví dụ `71,2% (412/579)`. Lát có mẫu số dưới 30 thì ghi rõ là ít mẫu. Dùng cùng điều kiện lọc hộp nhãn cho v1 và v2. Một hộp được tính vào tử số khi `lab_match >= 0`. Xem ví dụ ở mục 5 của `docs/lab-day28.html`.

| Lát | Định nghĩa | Recall v1 (a/b) | Recall v2 (a/b) | Nhận xét |
| --- | --- | --- | --- | --- |
| Khoảng cách 0–10 m | khoảng cách BEV từ tâm hộp nhãn tới xe ego (`hypot(x, y) < 10`) | | | |
| Khoảng cách 10–30 m | `10 <= hypot(x, y) < 30` | | | |
| Khoảng cách ≥ 30 m | `hypot(x, y) >= 30` | | | |
| Class 1..4 (hoặc từng class) | theo cột `cls` của hộp nhãn | | | |
| Class 5 | hộp nhãn có `cls == 5` | | | |
| < 8 điểm LiDAR trong hộp | theo cột `n_points < 8` với `src=label` của `support.csv` | | | |
| ≥ 8 điểm LiDAR trong hộp | theo cột `n_points >= 8` với `src=label` của `support.csv` | | | |
| Vị trí đầu / giữa / cuối sequence | chia theo khoảng frame `0–19`, `20–39`, `40–59` | | | |
| Gần khoảng đứt dữ liệu | trong vòng ±1–2 frame quanh khoảng đứt (`ego.json` có `T[k] == null`) | | | |
| Xa khoảng đứt dữ liệu | các frame còn lại không nằm gần khoảng đứt | | | |

## Lát nào suy giảm nhiều nhất từ v1 sang v2?

…

## Lát nào có recall thấp ở cả hai bản (khả năng không phải do mô hình)?

…

## Phân tích theo thời gian trong sequence

- Các khoảng đứt dữ liệu (`ego = null`) xuất hiện ở các sequence và frame nào: …
- Hiện tượng lỗi tập trung theo đoạn frame hoặc nhiều track cùng lỗi đồng thời: …
