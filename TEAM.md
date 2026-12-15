# Thành viên và phân công · Day 28

- Tên nhóm: **ChillCungAi**
- Mã nhóm dùng cho evalkit và giao diện: **`CHILLCUNGAI`**

| Họ và tên | MSSV | Vai trò | Phần việc |
| --- | --- | --- | --- |
| Đỗ Hoàng Anh | 2A202603187 | **P1** · Trưởng đánh giá | **Dẫn T2–T3:** chạy `evalkit` tái lập số liệu v1 & v2 (`ket-qua/metrics_repro.md`), cắt lát & phân tích theo thời gian/khoảng đứt (`ket-qua/slices.md`). **T4:** phân loại mẫu #01–#10, phản biện chéo #11–#15. **T6:** tính bảng Recall có trọng số theo class gửi P4; viết `report/team/2A202603187_DoHoangAnh.md`. **T7:** trình bày Slide 2–3 & làm Exit ticket. |
| Nguyễn Quốc Thắng | 2A202603158 | **P2** · Trưởng phân loại & **Phụ trách Bonus (+10đ)** | **Dẫn T4:** chạy `python -m evalkit --sample CHILLCUNGAI` tạo `ket-qua/sample40.json`; phân loại mẫu #11–#20, phản biện chéo #21–#25; hợp nhất 4 phần vào `ket-qua/triage.json` (đủ 40/40 mục, 100% `evidence` có số), trích danh sách `LBL` chuyển P3. **Phụ trách Phần nâng cao (+10đ):** hoàn thiện ≥ 5 tính năng trong `ket-qua/cvat_features.md` (+4đ), code & đo hiệu quả ≥ 1 tính năng trong `src/tinh-nang/` (+6đ), gửi nội dung Slide 6 cho P4. **T6:** thống kê nguyên nhân gốc gửi P4; viết `report/team/2A202603158_NguyenQuocThang.md`. **T7:** trình bày Slide 4, Slide 6 + Live Demo ≤ 2′ & làm Exit ticket. |
| Nguyễn Hoài Nam | 2A202603186 | **P3 + P5** · Trưởng sửa nhãn kiêm Điều phối | **Dẫn T1, T5 & Điều phối cả buổi:** giữ `TEAM.md`, kiểm `check_setup.py`, quản trị Git/NDA, kiểm stage và push 2 tag cứng `fixes-d28` (phút 110) & `nop-d28` (phút 135). **T4:** phân loại mẫu #21–#30, phản biện chéo #31–#35. **T5:** sửa nhãn dựa trên điểm LiDAR (≤ 30 thao tác) xuất `ket-qua/fixes.csv`, gửi căn cứ sửa cho P4. **T6:** viết `report/team/2A202603186_NguyenHoaiNam.md`. **T7:** hỗ trợ chất vấn phần sửa nhãn & làm Exit ticket. |
| Nguyễn Quang Thức | 2A202603116 | **P4** · Trưởng báo cáo | **Dẫn T6:** phối hợp quan sát bản đồ nhiệt ở T2–T3; **T4:** phân loại mẫu #31–#40, phản biện chéo #01–#05; **T6:** biên soạn báo cáo 1 trang `report/team/group_report.md`, chốt `ket-qua/decision.md` (Release / Hold / Rework kèm điều kiện), hoàn thiện 6 slide `ket-qua/present.pdf` (5 slide chính + Slide 6 Bonus từ P2), viết `report/team/2A202603116_NguyenQuangThuc.md`. **T7:** trình bày Slide 1 & 5, điều phối trả lời chất vấn & làm Exit ticket. |

| Mã | Vai trò | Dẫn chặng | Việc chính |
| --- | --- | --- | --- |
| P1 | Trưởng đánh giá | T2–T3 (10–45′) | Chạy `evalkit`, giữ `metrics_repro.md` và `slices.md`; mọi số đều có tử số và mẫu số |
| P2 | Trưởng phân loại | T4 (45–90′) | Giữ `triage.json`; mỗi nguyên nhân gốc có bằng chứng bằng số |
| P3 | Trưởng sửa nhãn | T5 (90–110′) | Giữ `fixes.csv`; mỗi thao tác sửa có bằng chứng LiDAR ghi kèm |
| P4 | Trưởng báo cáo | T6 (110–135′) | Giữ `report/team/group_report.md`, `decision.md`, `present.pdf` |
| P5 | Điều phối | cả buổi | Giữ giờ, kiểm mốc nộp và tag, giữ quy tắc bảo mật dữ liệu |

Trưởng đánh giá dẫn cả T2 và T3. Nhóm 5 người có Điều phối riêng. Nhóm 4 người giao Trưởng sửa nhãn kiêm Điều phối. Ở T4, chia 40 episode cho cả nhóm và phản biện chéo ít nhất 5 episode của người khác mỗi người.

Điền tệp này trước phút 10. Dùng mã nhóm 2–24 ký tự gồm chữ in hoa không dấu, số, dấu - hoặc _. Giữ nguyên mã đến lúc nộp. Từng thành viên ghi phần đóng góp và điều đã học vào [mẫu báo cáo cá nhân](templates/individual_report.md).

---

## Ma trận chia mẫu 40 Episode & Phản biện chéo (Chặng T4 · 45–90′)

> **Lưu ý bắt buộc:** Cả 4 thành viên đều mở `error_triage.html` và nhập đúng mã nhóm **`CHILLCUNGAI`** (in hoa, không dấu cách) để danh sách 40 episode giống hệt nhau. Mọi `evidence` bắt buộc phải chứa **ít nhất 1 con số** và câu lập luận rõ ràng.

| Thành viên | Vai | Episode gán chính (10 ep) | Phản biện chéo (≥ 5 ep) | Bàn giao trước phút 80 |
| --- | --- | --- | --- | --- |
| Đỗ Hoàng Anh (`2A202603187`) | P1 | Mẫu **#01 – #10** | Mẫu **#11 – #15** (của P2) | Xuất `triage.json` phần mình gửi P2 qua kênh nội bộ |
| Nguyễn Quốc Thắng (`2A202603158`) | P2 | Mẫu **#11 – #20** | Mẫu **#21 – #25** (của P3) | Gộp cả 4 file vào `error_triage.html`, xử lý trùng, xuất `ket-qua/triage.json` & `ket-qua/sample40.json` trước phút 90 |
| Nguyễn Hoài Nam (`2A202603186`) | P3 + P5 | Mẫu **#21 – #30** | Mẫu **#31 – #35** (của P4) | Xuất `triage.json` phần mình gửi P2; nhận lại danh sách `LBL` để làm T5 |
| Nguyễn Quang Thức (`2A202603116`) | P4 | Mẫu **#31 – #40** | Mẫu **#01 – #05** (của P1) | Xuất `triage.json` phần mình gửi P2; tổng hợp bảng đếm nguyên nhân cho T6 |

---

## Lộ trình thực hiện Phần nâng cao / Bonus (+10 điểm)

- **Người phụ trách:** **Nguyễn Quốc Thắng** (`2A202603158` · P2)
- **Mốc nộp:** Phút **135** (cùng tag `nop-d28`), trình diễn trực tiếp **≤ 2 phút** ở Slide 6 trong tổng 6 phút trình bày của nhóm.
- **Phân bổ thời gian tối ưu (không đè lên Chặng T4):**
  1. **Phút 10–45 (khi P1 đang làm T2–T3):** Khởi tạo script tính năng trong `src/tinh-nang/` tận dụng API `evalkit` (`load_seq`, `match_all`, `build_episodes`), ví dụ công cụ CLI kiểm tra **Sức khỏe Track / Phát hiện nhãn bất thường** (nhảy kích thước `l×w×h`, lật hướng `yaw`, hộp nhãn `0` điểm LiDAR, gợi ý nối track qua khoảng đứt).
  2. **Phút 45–90 (Chặng T4 chính của P2):** Tập trung hoàn thành 100% `sample40.json` và `triage.json`; đồng thời ghi nhanh ≥ 5 mã `sequence / track / episode` kèm con số thực tế tiêu biểu để làm dẫn chứng cho Phần A.
  3. **Phút 90–125 (khi P3 làm T5 và P4 viết báo cáo T6):**
     - Điền hoàn chỉnh ≥ 5 tính năng kèm số liệu thật vào `ket-qua/cvat_features.md` (**Phần A · +4 điểm**).
     - Chạy công cụ trong `src/tinh-nang/` trên `student_pack/`, lấy **1 con số đo hiệu quả** + hoàn thiện hướng dẫn chạy **≤ 5 dòng** (**Phần B · +6 điểm**).
     - Gửi tóm tắt danh sách tính năng + kết quả đo cho P4 trước **phút 125** để đưa vào **Slide 6** của `ket-qua/present.pdf`, và chuẩn bị kịch bản live demo ≤ 2 phút.

---

## Quy định sở hữu tệp & Quy trình Pull/Push (Tránh xung đột Git)

1. **Sau khi clone / pull về máy cá nhân:**
   ```sh
   git pull origin main
   python -m pip install -r requirements.txt
   ```
2. **Khi nhận `student_pack` từ Coach:** Giải nén để thư mục `student_pack/` nằm ngay gốc repo (cạnh `error_triage.html`), sau đó chạy:
   ```sh
   python check_setup.py
   ```
   *(Phải in ra `Sẵn sàng.`. Tuyệt đối không xóa `student_pack` khỏi `.gitignore`, không commit dữ liệu hay ảnh chụp màn hình dữ liệu VinFast).*
3. **Phân quyền chỉnh sửa tệp trên Git (mỗi tệp chỉ 1 người commit chính để không bị conflict):**
   - **Đỗ Hoàng Anh (P1):** `ket-qua/metrics_repro.md`, `ket-qua/slices.md`, `report/team/2A202603187_DoHoangAnh.md`
   - **Nguyễn Quốc Thắng (P2 + Bonus):** `ket-qua/sample40.json`, `ket-qua/triage.json`, `ket-qua/cvat_features.md`, `src/tinh-nang/*`, `report/team/2A202603158_NguyenQuocThang.md`
   - **Nguyễn Hoài Nam (P3 + P5):** `TEAM.md`, `ket-qua/fixes.csv` *(commit & tag `fixes-d28` đúng 1 lần ở phút 110)*, `report/team/2A202603186_NguyenHoaiNam.md`
   - **Nguyễn Quang Thức (P4):** `report/team/group_report.md`, `ket-qua/decision.md`, `ket-qua/present.pdf`, `report/team/2A202603116_NguyenQuangThuc.md`
4. **Trước mỗi lần commit:** Luôn kiểm tra `git status --short` và `git diff --cached --name-only` để chắc chắn chỉ stage đúng các tệp trong `SUBMISSION.md`.
