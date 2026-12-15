# Báo cáo cá nhân · Day 28

- MSSV: `2A202603186`
- Họ và tên: Nguyễn Hoài Nam
- Mã nhóm và vai trò: `CHILLCUNGAI` — **P3 + P5 · Trưởng sửa nhãn kiêm Điều phối**

## Việc đã thực hiện

- **Chặng T1 & Điều phối xuyên suốt (P5 · 0–180′):**
  - Khởi tạo và cấu hình repository nhóm `ChillCungAi`, chốt mã nhóm cố định `CHILLCUNGAI`, phân chia vai trò không chồng chéo tệp Git cho 4 thành viên và thiết lập khung hồ sơ chuẩn theo `SUBMISSION.md` — đường dẫn: `TEAM.md`.
  - Quản lý tiến độ các mốc nộp cứng, rà soát tuân thủ quy định bảo mật dữ liệu VinFast (giữ `student_pack/` và tệp nháp ngoài Git, kiểm tra `git status --short` và `git diff --cached --name-only` trước mọi commit), thực hiện gắn và đẩy 2 tag nộp bài `fixes-d28` (phút 110) và `nop-d28` (phút 135).
- **Chặng T4 — Phân loại mẫu 40 episode & Phản biện chéo (45–90′):**
  - Trực tiếp phân tích, kiểm chứng đám mây điểm LiDAR trên trình xem BEV (`error_triage.html`) và gán mã nguyên nhân gốc (`MDL / LBL / SNS / PRC`) kèm bằng chứng định lượng cho **10 episode mẫu #21–#30** của mã `CHILLCUNGAI`.
  - Thực hiện phản biện chéo độc lập **5 episode mẫu #31–#35** (của P4), đối chiếu chéo số điểm LiDAR, khoảng cách, khoảng đứt dữ liệu (`ego = null`) và hành vi của bản `v1` trước khi hợp nhất vào `ket-qua/triage.json`.
- **Chặng T5 — Trưởng sửa nhãn có bằng chứng LiDAR (P3 · 90–110′):**
  - Kiểm toán chất lượng các track nhãn trên 5 sequence độc lập với dự đoán của mô hình `v2`: chỉ sử dụng mật độ điểm phản xạ LiDAR trong hộp nhãn (`support.csv` với `src=label`), tính bất biến kích thước vật rắn (`l, w, h`), tính liên tục hướng (`yaw`) và quỹ đạo bù chuyển động xe thu (`ego.json`).
  - Lập, kiểm tra tính hợp lệ tuần tự từ trên xuống (bao gồm cập nhật trạng thái track sau các phép xóa/gộp/tách `30000 + dòng`) và xuất bảng sửa nhãn chính thức tại `ket-qua/fixes.csv` (trong giới hạn `≤ 30` thao tác), đồng thời biên soạn mục *Căn cứ sửa nhãn* cho `report/team/group_report.md`.
  - *(Cập nhật số liệu tổng hợp sau khi chốt T5: Đã thực hiện tổng cộng `[...]`/30 thao tác sửa nhãn hợp lệ trên 5 sequence; điểm chất lượng nhãn khôi phục do Coach phản hồi: `[...]`).*

## Kiểm chứng và điều đã học

- **Kết quả đã kiểm & cách kiểm:**
  - Để đảm bảo 100% thao tác trong `ket-qua/fixes.csv` là sửa lỗi nhãn thật sự chứ không phải sửa nhãn để ép khớp dự đoán `v2`, tôi đã áp dụng quy trình kiểm chứng 2 bước: (1) lọc ứng viên hoàn toàn không đọc `predictions.csv` (chỉ kiểm hộp nhãn `0` điểm LiDAR ở cự ly gần không bị che khuất, bước nhảy kích thước `l×w×h` vượt ngưỡng trên cùng một vật rắn, góc `yaw` lật ngược `> 120°` so với hai frame liền kề đã bù góc quay ego, và cặp track đứt ID khớp ngoại suy vị trí/kích thước); (2) mở trực tiếp từng track trên trình xem BEV của `error_triage.html` để xác nhận đám mây điểm LiDAR thực tế ủng hộ thao tác sửa và kiểm trạng thái tuần tự `0` dòng báo lỗi trước khi xuất tệp.
- **Điều đã học:**
  - Khi đánh giá sự suy giảm chỉ số giữa hai phiên bản mô hình (`v1 → v2`), chỉ số tổng hợp (như Recall gộp giảm `3,6` điểm phần trăm hay `IDSW` tăng từ `49` lên `94`) dễ dẫn tới kết luận sai lầm nếu quy toàn bộ trách nhiệm cho một phía. Việc phân tách theo đơn vị **episode** kết hợp bằng chứng vật lý độc lập từ điểm LiDAR (`n_points`, khoảng cách, bù chuyển động ego) là chìa khóa bắt buộc để tách bạch lỗi thật của mô hình (`MDL`) khỏi nhiễu nền do nhãn (`LBL`), giới hạn cảm biến ở xa/che khuất (`SNS`) và khoảng đứt quy trình dữ liệu (`PRC`), đồng thời giữ tính trung thực của tập kiểm thử khi sửa nhãn.
