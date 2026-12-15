# Báo cáo cá nhân · Day 28

- MSSV: `2A202603158`
- Họ và tên: Nguyễn Quốc Thắng
- Mã nhóm và vai trò: `CHILLCUNGAI` — **P2 · Trưởng phân loại & Phụ trách Phần nâng cao (Bonus +10đ)**

## Việc đã thực hiện

- **T4 (Khởi tạo mẫu & Phân loại):** Chạy `python -m evalkit --sample CHILLCUNGAI` xuất `ket-qua/sample40.json` và đối chiếu khớp với `error_triage.html`; trực tiếp phân loại 10 episode mẫu **#11–#20** và phản biện chéo ≥ 5 episode (**#21–#25**) của P3.
- **T4 (Hợp nhất & Kiểm soát chất lượng bằng chứng):** Thu thập kết quả từ 4 thành viên, hợp nhất trên `error_triage.html`, giải quyết các mục xung đột, kiểm tra đủ 40/40 mục đều có mã nguyên nhân gốc hợp lệ và bằng chứng chứa số liệu lập luận rõ ràng — xuất `ket-qua/triage.json`.
- **T5 & T6 (Bàn giao số liệu):** Trích xuất danh sách episode lỗi nhãn (`LBL`) bàn giao cho P3 sửa nhãn và tổng hợp bảng phân bố `MDL / LBL / SNS / PRC` gửi P4 đưa vào `report/team/group_report.md`.
- **Phần nâng cao / Bonus (+10 điểm):**
  - **Phần A (+4đ):** Tổng hợp và đặc tả ≥ 5 tính năng CVAT gắn với số liệu lỗi thực tế của nhóm tại `ket-qua/cvat_features.md`.
  - **Phần B (+6đ):** Xây dựng công cụ thực thi trên dữ liệu thực hành tại `src/tinh-nang/`, đo lường con số hiệu quả, cung cấp nội dung Slide 6 cho `ket-qua/present.pdf` và trình diễn trực tiếp ≤ 2 phút.
- *(Điền bổ sung thống kê tổng hợp từ 40 episode và con số hiệu quả của tính năng Bonus...)*

## Kiểm chứng và điều đã học

- **Kết quả đã kiểm & cách kiểm:** *(Nêu một trường hợp giả thuyết cạnh tranh giữa hai mã nguyên nhân, phép đo đã dùng để kiểm chứng và phân biệt...)*
- **Điều đã học:** *(Nêu một bài học rút ra khi phân tích theo đơn vị episode thay vì từng frame rời rạc, dùng số liệu tổng hợp...)*
