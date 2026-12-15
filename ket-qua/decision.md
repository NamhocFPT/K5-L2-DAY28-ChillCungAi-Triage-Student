# Quyết định — Nhóm ChillCungAi

- Mã nhóm: `CHILLCUNGAI`
- Phụ trách chính: **Nguyễn Quang Thức** (`2A202603116` · P4 — Trưởng báo cáo)

Release = đủ tốt để dùng tiếp; Hold = chưa đủ bằng chứng, nêu phép đo cần làm; Rework = lỗi đã xác nhận, nêu phần phải làm lại và ai làm.

| Đối tượng (bản mô hình / sequence) | Quyết định | Lý do (kèm số liệu) | Điều kiện / việc cần làm |
| --- | --- | --- | --- |
| Mô hình v2 | **Rework** | Recall 79,8% (5438/6816) so với 83,4% của v1 trên cùng nhãn; 245 hộp chỉ v1 khớp, 0 hộp chỉ v2 khớp; class 5 giảm 84,5% → 44,3%; IDSW 49 → 94; dài class 3 chỉ 0,62 lần nhãn. Recall có trọng số 83,5% → 78,1% | Đội mô hình sửa class 5, liên kết track và hồi quy kích thước class 3. Release khi trên cùng 5 sequence: recall class 5 ≥ 84,5%, IDSW ≤ 49, tỉ lệ dài class 3 trong 0,9–1,1. Đến lúc đó giữ v1 |
| Bộ nhãn sequence_01 | **Rework** (đã sửa) | 11/30 thao tác: 2 lật yaw, 3 sai class, 1 hộp trùng (IoU 0,91–0,93), 5 track bị chia ID | Đã sửa trong `fixes.csv`; còn một hộp 0 điểm suốt 5 frame cần kiểm tia LiDAR trước khi xóa |
| Bộ nhãn sequence_02 | **Release** | Recall v1 91,5% (987/1079), cao nhất 5 sequence; chỉ 2/30 thao tác (lật yaw 178,8–179,4°) | Không cần thêm; giữ nguyên sau 2 thao tác sửa |
| Bộ nhãn sequence_03 | **Hold** | Nhãn lệch 1 frame sau khoảng đứt frame 21: frame 22–26 cả v1 và v2 sót 85/91 hộp, dự đoán khớp nhãn frame trước (IoU 0,80–0,94); 7/30 thao tác | Đồng bộ lại nhãn từ frame 22 rồi đo lại recall đoạn này; Release nếu recall frame 22–26 về gần mức frame 21 (v1 sót 2/53) |
| Bộ nhãn sequence_04 | **Release** có điều kiện | 4/30 thao tác; recall thấp ở frame 10–24 do mất điểm theo vùng (cả hai bản cùng sót), không do nhãn | Loại frame 10–24 khỏi đánh giá mô hình đến khi kiểm xong cảm biến |
| Bộ nhãn sequence_05 | **Rework** (đã sửa một phần) | 6/30 thao tác (hộp không có vật, kích thước trôi, sai class); còn một nhãn thiếu 5 frame giữa track mà cả hai bản đều dự đoán đúng chỗ (1 117–1 169 điểm) | Thêm nhãn thiếu (không có thao tác trong bảng sửa); đánh giá lại sau khi thêm |
| Quy trình thu thập / ghép dữ liệu | **Rework** | 12 khoảng đứt ở 4/5 sequence; lệch 1 frame sau khoảng đứt ở `sequence_03`; mất điểm theo cung góc ở `sequence_03` (frame 38–50), `sequence_04` (frame 10–24), `sequence_05` (frame 38–52) | Kiểm đồng bộ thời gian nhãn–LiDAR sau mỗi khoảng đứt; kiểm cảm biến/che chắn ở các cung góc mất điểm; đánh dấu đoạn này trong dữ liệu đánh giá |
