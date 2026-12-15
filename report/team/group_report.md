# Báo cáo gửi đội mô hình — Nhóm ChillCungAi

- Mã nhóm: `CHILLCUNGAI`
- Phụ trách tổng hợp: **Nguyễn Quang Thức** (`2A202603116` · P4 — Trưởng báo cáo)

Một trang. Chỉ ghi số tổng hợp; không dán ảnh, nhãn hay số liệu từng hộp của dữ liệu VinFast.

## Kết luận ngắn (2 câu)

Recall của v2 giảm 3,6 điểm so với v1 trên **cùng nhãn và cùng điểm LiDAR** (245 hộp chỉ v1 khớp, 0 hộp chỉ v2 khớp), và 210/245 hộp mất là người đi bộ (class 5), nên suy giảm chủ yếu do mô hình chứ không do nhãn như đội mô hình kết luận. Nhãn có lỗi thật (6/40 episode mẫu, đã sửa 30 thao tác) nhưng lỗi nhãn và cảm biến làm cả hai bản cùng sót, không tạo ra chênh lệch v1 → v2.

## Suy giảm recall và phân loại nguyên nhân

Recall gộp v1 = 83,4% (5683/6816), v2 = 79,8% (5438/6816). Chênh lệch = −3,6 điểm phần trăm. Precision 96,8% → 95,9%; F1 89,6% → 87,1%; IDSW 49 → 94; Frag 207 → 225 (BEV IoU ≥ 0,3, không xét class; kết luận giữ nguyên ở IoU 0,5 và 0,7).

| Nguyên nhân | Số episode trong mẫu v2 | Số đã phân loại dùng làm mẫu số |
| --- | --- | --- |
| MDL | 25 | 40 |
| LBL | 6 | 40 |
| SNS | 8 | 40 |
| PRC | 1 | 40 |

**Quy phần chênh lệch:** so cùng hộp nhãn giữa hai bản, toàn bộ 245 hộp mất là hộp v1 khớp còn v2 không, trên cùng nhãn và cùng điểm LiDAR, nên phần chênh lệch quy cho MDL; trong đó 210 hộp là class 5 (bỏ class 5 ra, recall chỉ giảm 0,6 điểm: 83,3% → 82,7%). **Giới hạn:** mẫu 40 episode ưu tiên tối đa 24 episode loại id/cls/yaw/size nên tỉ lệ 25/40 MDL **không** đại diện cho toàn bộ 1 009 episode; một số nhãn trong 245 hộp vẫn có thể sai; các lỗi SNS/LBL/PRC kéo recall chung xuống ở cả hai bản (hộp < 8 điểm: 8,2% ở v1, 8,0% ở v2) nhưng không giải thích được chênh lệch.

## Căn cứ sửa nhãn

`fixes.csv` có 30 thao tác (số thứ tự theo dòng, không kể tiêu đề), mỗi thao tác dựa trên điểm LiDAR hoặc tính nhất quán của chính track, không dựa trên việc làm nhãn khớp dự đoán v2.

| Thao tác | Lý do | Phép đo đã kiểm |
| --- | --- | --- |
| #1 `delete_label` | Hộp không có vật | 0 điểm ở 5/5 frame, cả v1 và v2 không phát hiện ở frame nào |
| #20 `delete_label` | Hộp trùng | Track nhảy 4,32 m rồi chồng lên một nhãn khác (IoU 0,91–0,93), làm cả v1 và v2 tráo ID |
| #2–#11 `set_yaw` | Hướng lật 1 frame | Lệch 160,8–180,0° so với frame kề; sau sửa còn 0,2–19,0°; 15–137 điểm trong hộp |
| #12–#16 `set_class` | Sai class | Kích thước gần trung vị class mới hơn hẳn class cũ (khoảng cách log 0,08–0,45 so với 1,07–2,02) |
| #17–#19, #21–#22 `set_size` | Kích thước trôi trong track | Ví dụ rộng 2,74–4,64 m trong một track class 3; dài 4,39–7,00 m; một track class 1 rộng 2,55–2,70 m trong khi chỉ 0,4% hộp class 1 rộng ≥ 2,5 m |
| #23–#30 `merge` | Một vật bị chia 2 ID | Cùng class, không chồng frame, cách 1–7 frame; sau bù chuyển động xe thu hai đầu track cách nhau 0,0–1,1 m |

Không sửa được bằng thao tác có sẵn, chuyển thành khuyến nghị: (1) một nhãn thiếu 5 frame giữa track trong khi cả hai bản dự đoán đúng chỗ (1 117–1 169 điểm) — cần thao tác thêm nhãn; (2) nhãn `sequence_03` lệch 1 frame sau khoảng đứt frame 21 — sửa đồng bộ ở quy trình, không sửa từng hộp; (3) một hộp 0 điểm suốt 5 frame chưa đủ căn cứ để xóa (có thể bị che) — cần kiểm tia LiDAR. Phần chất lượng nhãn khôi phục: ghi khi coach trả kết quả.

## Phát hiện

| # | Nguyên nhân gốc | Bằng chứng (số) | Khuyến nghị | Ưu tiên |
| --- | --- | --- | --- | --- |
| 1 | MDL — v2 kém ở người đi bộ (class 5) | Recall class 5: 84,5% (441/522) → 44,3% (231/522); với hộp ≥ 8 điểm vẫn 94,5% → 49,1%; ở 10–30 m 91,2% → 19,1% | Không phát hành v2; kiểm lại dữ liệu huấn luyện / ngưỡng của class 5 trong v2, so lại trên cùng tập | 1 |
| 2 | MDL — tracker v2 kém ổn định ID | IDSW 49 → 94 (đếm liền kề: 27 → 51); trong mẫu 10 episode `id` là MDL vì v1 giữ ID trên cùng track | Kiểm tham số liên kết/giữ track của v2 | 2 |
| 3 | MDL — v2 thu ngắn chiều dài class 3 | Tỉ lệ dài v2/nhãn trung vị 0,62 (v1: 1,00) trên 125/125 cặp class 3, chiều rộng giữ 1,00; 6/7 episode `size` trong mẫu | Sửa đầu hồi quy kích thước cho class 3 | 2 |
| 4 | PRC — nhãn lệch 1 frame sau khoảng đứt | `sequence_03` frame 22–26: cả v1 và v2 sót 85/91 hộp; dự đoán khớp nhãn của frame trước với IoU 0,80–0,94 | Đồng bộ lại nhãn với frame LiDAR sau mỗi khoảng đứt | 2 |
| 5 | SNS — mất điểm theo cung góc | `sequence_05` frame 45: 14/15 hộp trong cung 70°–170° có 0 điểm (ngoài cung 5/22); `sequence_03` frame 38–50 và `sequence_04` frame 10–24 tương tự; 8/40 episode | Kiểm cảm biến/che chắn; loại các đoạn này khỏi đánh giá mô hình | 3 |
| 6 | LBL — nhãn trùng, thiếu, sai class/kích thước/hướng | 6/40 episode; 30 thao tác sửa ở trên | Thêm kiểm tự động trong CVAT (xem `ket-qua/cvat_features.md`) | 3 |

## Recall có trọng số theo class

Trọng số 2 cho class 4 và class 5, trọng số 1 cho class 1–3. Lý do: theo kích thước trung vị, class 5 (0,8 × 0,8 × 1,7 m) là người đi bộ và class 4 (2,3 × 0,8 × 1,4 m) là xe hai bánh — người tham gia giao thông dễ bị tổn thương, bỏ sót nguy hiểm hơn. Cùng trọng số và cách khớp cho v1 và v2.

| Phiên bản | Tổng trọng số hộp nhãn đã khớp | Tổng trọng số mọi hộp nhãn | Recall có trọng số |
| --- | --- | --- | --- |
| v1 | 7 231 | 8 658 | 83,5% |
| v2 | 6 762 | 8 658 | 78,1% |

Recall có trọng số giảm 5,4 điểm, lớn hơn mức giảm 3,6 điểm của recall thường, vì phần mất tập trung ở class 5. IDSW báo riêng: 49 (v1) → 94 (v2).

## Quyết định: Rework mô hình v2 — điều kiện: recall class 5 ≥ 84,5% và IDSW ≤ 49 trên cùng 5 sequence, tỉ lệ dài class 3 trong 0,9–1,1; giữ v1 đến khi đạt.

Chi tiết trong `ket-qua/decision.md`.
