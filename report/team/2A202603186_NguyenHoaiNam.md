# Báo cáo cá nhân · Day 28

- MSSV: `2A202603186`
- Họ và tên: Nguyễn Hoài Nam
- Mã nhóm và vai trò: `CHILLCUNGAI` — **P3 + P5 · Trưởng sửa nhãn kiêm Điều phối**

## Việc đã thực hiện

- **Chặng T1 & Điều phối xuyên suốt (P5 · 0–180′):**
  - Thiết lập và cấu hình repository nhóm `ChillCungAi`, chốt mã nhóm cố định `CHILLCUNGAI`, phân chia vai trò không chồng chéo tệp Git cho 4 thành viên và khởi tạo khung hồ sơ chuẩn theo `SUBMISSION.md` — đường dẫn: `TEAM.md`.
  - Xác thực gói dữ liệu `student_pack` bằng `python check_setup.py` (`Sẵn sàng.`) và `pytest` (`9/9` bài kiểm thử đạt), kiểm soát tuân thủ NDA dữ liệu VinFast (giữ `student_pack/` và tệp nháp ngoài Git, kiểm tra `git status --short` và `git diff --cached --name-only` trước mọi commit) và chuẩn bị sẵn sàng kiểm cổng tự động cho 2 mốc tag cứng `fixes-d28` (phút 110) và `nop-d28` (phút 135).
- **Chặng T4 — Phân loại mẫu 40 episode & Phản biện chéo (45–90′):**
  - Trực tiếp phân tích định lượng (mật độ điểm LiDAR trong hộp, cung góc mù cảm biến, độ lệch kích thước giữa `v1` và `v2`, khoảng đứt `ego = null`) và gán mã nguyên nhân gốc kèm bằng chứng chứa số cho **10 episode mẫu #21–#30** của mã `CHILLCUNGAI` (`7 MDL`, `3 SNS`).
  - Thực hiện phản biện chéo độc lập **5 episode mẫu #31–#35** (của P4: `3 MDL`, `2 SNS`), sẵn sàng nhập gộp vào `ket-qua/triage.json`.
- **Chặng T5 — Trưởng sửa nhãn có bằng chứng LiDAR (P3 · 90–110′):**
  - Kiểm toán chất lượng nhãn trên 5 sequence hoàn toàn độc lập với dự đoán `v2`: chỉ sử dụng `labels.csv`, mật độ điểm LiDAR (`support.csv` với `src=label` và `bev_points`), tính bất biến vật rắn và quỹ đạo bù chuyển động xe thu (`ego.json`).
  - Lập, đối chiếu với 6 episode `LBL` trong `triage.json` cùng P2, kiểm định hợp lệ tuần tự từ trên xuống (`30/30` dòng hợp lệ) và xuất bảng sửa nhãn chính thức tại `ket-qua/fixes.csv` gồm **30/30 thao tác**: `2 delete_label` (1 nhãn ma `0` điểm ngoài vùng mù có tia LiDAR đi xuyên qua; 1 hộp trùng `L1434` ở `sequence_01` f56–59 nhảy `4,32 m` rồi chồng lên track nhãn khác với IoU `0,91–0,93`), `10 set_yaw` (lỗi lật đầu đuôi `~180°` đơn lẻ trên track có `15–137` điểm LiDAR), `5 set_class` (sai class rõ ràng so với kích thước vật lý cụm điểm), `5 set_size` (nhảy kích thước đột biến trong cùng track, gồm `L1420` ở `sequence_05` rộng `2,55–2,70 m` trong khi chỉ `0,4%` hộp class 1 rộng ≥ `2,5 m`), và `8 merge` (nối track đứt ID không qua khoảng đứt với sai số vị trí ngoại suy `0,07–0,31 m`).

## Kiểm chứng và điều đã học

- **Kết quả đã kiểm & cách kiểm:**
  - Khi kiểm tra tổng hợp các hộp nhãn class 3 trên cả 5 sequence (`n = 125` hộp khớp), tỷ lệ chiều dài `pred_l / lab_l` của `v1` đạt trung vị `0,998` (`0,993` gần khoảng đứt vs `1,000` xa khoảng đứt), trong khi `v2` tụt xuống **`0,619`** ở cả hai vùng (`0,616` gần khoảng đứt vs `0,620` xa khoảng đứt). Phép kiểm này bác bỏ giả thuyết quy trình (`PRC`) và chứng minh lỗi co kích thước trên các episode gần khoảng đứt thực chất là lỗi mô hình hệ thống của `v2` (`MDL`).
  - Đồng thời, kiểm tra phân bố góc phương vị điểm LiDAR đã phát hiện 4 phân đoạn mất điểm theo cung góc rộng (`≥ 100°`) trong 4/5 sequence (`13–15/60` frame mỗi sequence đó), giúp tránh việc xóa nhầm các hộp nhãn thật đang đi qua vùng mù cảm biến (`SNS`) trong `ket-qua/fixes.csv`.
- **Điều đã học:**
  - Việc kiểm chứng bằng **số liệu tổng hợp kết hợp quy luật vật lý cảm biến** (tia LiDAR bị chắn/vùng mù góc so với khoảng trống xuyên tia, và đối chiếu hành vi `v1` vs `v2` ngoài vùng khoảng đứt) là bắt buộc để không gán sai nguyên nhân giữa `PRC`/`SNS`/`LBL` với `MDL`, đồng thời giữ được tính trung thực tuyệt đối khi sửa nhãn.
