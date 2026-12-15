# Báo cáo cá nhân · Day 28

- MSSV: `2A202603158`
- Họ và tên: Nguyễn Quốc Thắng
- Mã nhóm và vai trò: `CHILLCUNGAI` — **P2 · Trưởng phân loại & Phụ trách Phần nâng cao (Bonus +10đ)**

## Việc đã thực hiện

- **T4 (Khởi tạo mẫu & Phân loại):** Chạy `python -m evalkit --sample CHILLCUNGAI` xuất `ket-qua/sample40.json` và đối chiếu khớp với `error_triage.html`; trực tiếp phân loại 10 episode mẫu **#11–#20** và phản biện chéo ≥ 5 episode (**#21–#25**) của P3.
- **T4 (Hợp nhất & Kiểm soát chất lượng bằng chứng):** Thu thập kết quả từ 4 thành viên, hợp nhất trên `error_triage.html`, giải quyết các mục xung đột, kiểm tra đủ 40/40 mục đều có mã nguyên nhân gốc hợp lệ và bằng chứng chứa số liệu lập luận rõ ràng — xuất `ket-qua/triage.json`.
- **T5 & T6 (Bàn giao số liệu):** Trích xuất danh sách episode lỗi nhãn (`LBL`) bàn giao cho P3 sửa nhãn và tổng hợp bảng phân bố `MDL / LBL / SNS / PRC` gửi P4 đưa vào `report/team/group_report.md`.
- **Phần nâng cao / Bonus (+10 điểm):**
  - **Phần A (+4đ):** Đặc tả 5 tính năng CVAT (cảnh báo nhảy kích thước, lật yaw, hộp 0 điểm LiDAR, gợi ý nối track, đánh dấu khoảng đứt ego) tại `ket-qua/cvat_features.md`.
  - **Phần B (+6đ):** Viết `src/tinh-nang/track_health.py` hiện thực tính năng #1–#4 (cảnh báo `SIZE` / `YAW` / `EMPTY` / `BREAK`, có bù chuyển động xe thu khi nối track). Kết quả trên 5 sequence: 1 542 cảnh báo, chỉ cần xem 1 431/6 816 hộp (21,0%) thay vì rà toàn bộ; 64/133 episode `size/yaw/id` phía nhãn (48,1%) trùng cảnh báo.
  - **Công cụ hỗ trợ T4:** `src/tinh-nang/check_triage.py` hợp nhất 4 phần triage, kiểm 40/40, báo trùng / evidence không có số và in bảng đếm nguyên nhân cho P4.
- **Thống kê nguyên nhân gốc trên 40 episode mẫu:** LBL 6/40 · MDL 25/40 · SNS 8/40 · PRC 1/40 (từ `check_triage.py` trên `ket-qua/triage.json`). Khi hợp nhất, tôi kiểm lại #31–#40 bằng so khớp v1/v2 và đổi 5 mã có bằng chứng ngược: 2 miss class 5 từ LBL sang MDL (v1 khớp 7/8 và 5/5 frame), 1 fp từ MDL sang LBL (nhãn thủng frame 10–14 trong khi v1 và v2 cùng dự đoán), 1 miss từ SNS sang LBL (hộp 0 điểm duy nhất trong frame), 1 miss từ LBL sang PRC (nhãn lệch 1 frame sau khoảng đứt, IoU 0,80–0,94 với nhãn frame trước). Sau phản biện của P3, tôi đổi #18 của mình từ LBL sang MDL: track cao 2,13–2,48 m là cỡ class 2 (70,7% hộp class 2 cao ≥ 2,1 m so với 2,3% ở class 1), còn mô hình nhảy class 2 → 1 → 2 qua frame 31–34.

## Sử dụng công cụ AI (đã được coach cho phép)

- **Công cụ:** Claude Code (Anthropic).
- **AI đã làm:** viết mã `src/tinh-nang/track_health.py` và `src/tinh-nang/check_triage.py` dựa trên API `evalkit` có sẵn; soạn khung 5 tính năng và mục Phần B trong `ket-qua/cvat_features.md`; soạn khung báo cáo này; điền số liệu tổng hợp vào `cvat_features.md` và mục Phần B ở trên từ kết quả chạy công cụ.
- **AI chạy trên dữ liệu:** giải nén `student_pack/` vào repo (đã `.gitignore`), chạy `check_setup.py`, `python -m evalkit --sample CHILLCUNGAI`, `--metrics all [--v1]` và `track_health.py` ngay trên máy nhóm. Phần Bonus chỉ dùng kết quả tổng hợp (theo sequence / gộp); riêng phần triage (mục dưới) AI có đọc số đo theo episode, theo track và theo frame (số điểm, kích thước, yaw) của 15 episode được giao, qua script chạy trên máy, không đọc nguyên tệp CSV.
- **AI soạn nháp triage:** theo yêu cầu của tôi, AI đọc số đo tổng hợp theo episode (số điểm LiDAR, khoảng cách, IoU, so khớp v1/v2, kích thước trung vị theo class) và soạn nháp mã nguyên nhân + `evidence` cho episode #11–#20 (`ket-qua/triage_p2_11-20.json`) và ý kiến phản biện #21–#25 (`ket-qua/phan_bien_p2_21-25.json`). Sau khi kiểm lại bằng so khớp v1/v2 và phản biện chéo, 2 mã trong phần của tôi đã đổi so với nháp đầu: #16 từ MDL sang LBL (nhãn 1434 chồng nhãn 1404, IoU 0,93, cả v1 lẫn v2 cùng tráo ID) và #18 từ LBL sang MDL (theo phản biện của P3: track cỡ class 2, mô hình nhảy class 2 → 1 → 2). Tôi xem lại các mục trên `error_triage.html` (BEV, đồ thị số điểm) trước khi nộp.
- **AI hỗ trợ hợp nhất:** gộp 4 phần thành `ket-qua/triage.json`, đưa góp ý phản biện của P1 vào #11–#15, sửa một câu sai về v1 ở #24 theo xác nhận của P3, và đo lại #31–#40 bằng so khớp v1/v2 (5 mã đổi kèm bằng chứng, đã báo người gán).
- **Cách tôi kiểm lại:** đọc lại mã; chạy hai công cụ trên gói dữ liệu giả có lỗi cài sẵn (`track_health.py` bắt đủ 4/4 loại lỗi, nối track sau bù ego lệch 0,00 m; `check_triage.py` báo đúng mục trùng, thiếu, evidence không có số); đối chiếu cảnh báo của `track_health.py` với `triage.json`: công cụ có cảnh báo trên 4/4 episode LBL phía nhãn (SIZE, BREAK, EMPTY đúng loại lỗi đã gán), nhưng cũng cảnh báo trên 13/23 episode MDL phía nhãn, nên công cụ chỉ khoanh vùng cần xem chứ không thay được phân loại.

## Kiểm chứng và điều đã học

- **Kết quả đã kiểm & cách kiểm:** 4 episode `size` class 3 trong mẫu (#15, #21, #22, #23) có thể là LBL (nhãn trôi kích thước, ví dụ track 1115 giảm từ 10,02 xuống 6,88 m giữa frame 1 và 2) hoặc MDL. Phép đo phân biệt: tỉ lệ chiều dài dự đoán/nhãn trên toàn bộ 125 cặp class 3 là **0,62 ở v2 nhưng 1,00 ở v1**, còn chiều rộng giữ 1,00 ở cả hai bản; 4 episode có tỉ lệ 0,61–0,63. Vì vậy chọn MDL (v2 thu ngắn chiều dài class 3 hệ thống), còn phần trôi kích thước nhãn chỉ ghi là ứng viên sửa ở T5.
- **Điều đã học:** Số liệu theo frame dễ dẫn tới kết luận sai, phải đối chiếu từng episode với v1. Ở sequence_04 frame 20–24, recall cả frame chỉ ~53% và có 77 episode chồng nhau, nên tôi nghĩ đây là lỗi quy trình (PRC). Nhưng với episode #25 (track 1246, 590–1 058 điểm), v1 khớp chính track này ở frame 20–23 còn v2 bỏ sót, nên mã đúng là MDL. Tương tự, #16 trông như v2 đổi ID, nhưng v1 cũng đổi ID ở cùng frame; nguyên nhân thật là hai nhãn 1404 và 1434 chồng nhau (IoU 0,93), nên mã đúng là LBL.
