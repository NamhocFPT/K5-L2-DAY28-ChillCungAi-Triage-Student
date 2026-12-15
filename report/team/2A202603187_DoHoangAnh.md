# Báo cáo cá nhân · Day 28

- MSSV: `2A202603187`
- Họ và tên: Đỗ Hoàng Anh
- Mã nhóm và vai trò: `CHILLCUNGAI` — **P1 · Trưởng đánh giá**

## Việc đã thực hiện

- **T2 (Tái lập số liệu):** Chạy `evalkit` cho cả `v1` và `v2` trên từng sequence và gộp 5 sequence, đối chiếu với thẻ báo cáo công bố, kiểm tra độ nhạy ngưỡng `--iou` và `--consecutive-idsw`, ghi đầy đủ tử số/mẫu số vào `ket-qua/metrics_repro.md`.
- **T3 (Cắt lát & phân tích thời gian):** Tính recall `v1` và `v2` theo các lát khoảng cách BEV, class, mật độ điểm LiDAR (`support.csv`) và khoảng đứt dữ liệu (`ego.json`), hoàn thiện `ket-qua/slices.md`.
- **T4 (Phân loại mẫu 40 episode):** Phân loại nguyên nhân gốc kèm bằng chứng số cho 10 episode mẫu **#01–#10** và phản biện chéo ≥ 5 episode (**#11–#15**) của P2 — đóng góp vào `ket-qua/triage.json`.
- **T6 (Recall có trọng số theo class):** Tính toán tử số, mẫu số và tỷ lệ Recall có trọng số theo class cho `v1` và `v2` cung cấp vào `report/team/group_report.md`.
- **Phát hiện chính (số tổng hợp):**
  - Class 5 gây ra phần lớn mức giảm recall: từ 84,5% (441/522) xuống 44,3% (231/522), chiếm 210/245 hộp mất. Bỏ class 5 ra, recall chỉ giảm 0,6 điểm thay vì 3,6 điểm.
  - v2 vẽ ngắn cả 125/125 hộp class 3 đã khớp (trung vị 0,62 lần chiều dài nhãn). Recall ở IoU 0,3 không thấy lỗi này; ở IoU 0,7, recall class 3 là 124/155 với v1 và 0/155 với v2.
  - Recall có trọng số (class 4–5 = 2, còn lại = 1) giảm từ 83,5% (7231/8658) xuống 78,1% (6762/8658), tức 5,4 điểm so với 3,6 điểm ở recall thường.
- **Phân loại #01–#10:** 8 MDL, 2 LBL. **Phản biện #11–#15:** đồng ý cả 5 mã, đề xuất bổ sung số đo cho bằng chứng.
- **Công cụ AI (được coach cho phép):** hỗ trợ viết script đo, rà bằng chứng #01–#15 và soạn nháp các tệp trên.

## Kiểm chứng và điều đã học

- **Kết quả đã kiểm & cách kiểm:** v2 giảm recall so với v1 là kết quả vững.
  - Số gộp của nhóm khớp công bố ở cả 8 chỉ số; script cắt lát cho cùng tử số và mẫu số với `python -m evalkit --metrics all`.
  - Đổi riêng ngưỡng IoU sang 0,5 và 0,7 thì v2 vẫn thấp hơn v1 lần lượt 3,5 và 4,2 điểm.
  - Script cắt lát được thử trên dữ liệu giả có đáp án biết trước, 19 phép đối chiếu đều khớp.
- **Điều đã học:** Một chỉ số gộp có thể che lỗi. Recall class 3 ở IoU 0,3 bằng nhau giữa hai bản (125/155), nên nhìn riêng số này sẽ tưởng v2 không có vấn đề với xe lớn. Chỉ khi đổi ngưỡng và đo thêm chiều dài hộp mới thấy v2 sai có hệ thống. Vì vậy cần cắt lát và kiểm độ nhạy trước khi kết luận.
