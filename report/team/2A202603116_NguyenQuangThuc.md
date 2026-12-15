# Báo cáo cá nhân · Day 28

- MSSV: `2A202603116`
- Họ và tên: Nguyễn Quang Thức
- Mã nhóm và vai trò: `CHILLCUNGAI` — **P4 · Trưởng báo cáo**

## Việc đã thực hiện

- **T2–T3 (Phối hợp quan sát):** Cùng P1 rà soát thẻ báo cáo và hình dạng lỗi trên bản đồ nhiệt episode (`error_triage.html`) để định hình khung lập luận sớm.
- **T4 (Phân loại mẫu 40 episode):** Phân loại nguyên nhân gốc kèm bằng chứng số cho 10 episode mẫu **#31–#40** và phản biện chéo ≥ 5 episode (**#01–#05**) của P1 — đóng góp vào `ket-qua/triage.json`.
- **T6 (Trưởng báo cáo & Quyết định):** Tổng hợp toàn bộ bằng chứng từ T2–T5 để biên soạn báo cáo 1 trang gửi đội mô hình tại `report/team/group_report.md` (nêu rõ phát hiện, khuyến nghị, giới hạn quy phần chênh lệch recall, recall có trọng số); lập bảng quyết định `Release / Hold / Rework` kèm điều kiện định lượng tại `ket-qua/decision.md`; thiết kế bộ 6 slide trình bày `ket-qua/present.pdf` (5 slide chính + Slide 6 phần nâng cao phối hợp cùng P2).
- Nhóm quyết định **Rework mô hình v2**, giữ v1 cho đến khi v2 đạt recall class 5 ít nhất 84,5%, IDSW không quá 49 và tỉ lệ chiều dài class 3 nằm trong khoảng 0,9–1,1 lần nhãn. Lý do là recall v2 giảm từ 83,4% xuống 79,8%, class 5 giảm mạnh từ 84,5% xuống 44,3% và IDSW tăng từ 49 lên 94 trên cùng bộ dữ liệu.

## Kiểm chứng và điều đã học

- **Kết quả đã kiểm & cách kiểm:** Đối chiếu mẫu 40 episode với số liệu cắt lát cho thấy kết luận về mô hình nhất quán: mẫu có 25/40 episode MDL, còn cắt lát class 5 ghi nhận recall giảm từ 84,5% xuống 44,3% và ở các hộp có ít nhất 8 điểm vẫn giảm từ 94,5% xuống 49,1%. Tôi kiểm tra lại bảng `triage.json`, các tử số/mẫu số trong báo cáo và điều kiện quyết định để tránh suy ra nguyên nhân chỉ từ một mẫu ưu tiên.
- **Điều đã học:** Không thể dùng tỉ lệ nguyên nhân trong mẫu 40 episode để đại diện trực tiếp cho toàn bộ 1.009 episode; cần ghi rõ giới hạn và đối chiếu với lát dữ liệu đầy đủ. Quyết định kỹ thuật nên có điều kiện đo được, như recall class 5, IDSW và tỉ lệ kích thước, thay vì chỉ dựa vào recall gộp hoặc hình ảnh bản đồ nhiệt.
