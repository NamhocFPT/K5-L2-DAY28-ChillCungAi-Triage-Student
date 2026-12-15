# Phần nâng cao (Bonus +6đ) · Tính năng hỗ trợ CVAT — Nhóm ChillCungAi

- Mã nhóm: `CHILLCUNGAI`
- Phụ trách: **Nguyễn Quốc Thắng** (`2A202603158` · P2)

## Yêu cầu chấm điểm Phần B (+6 điểm) theo Rubric
1. Hiện thực thật **ít nhất 1 tính năng** đã đề xuất trong bảng Phần A (`ket-qua/cvat_features.md`).
2. Chạy trực tiếp trên gói dữ liệu được giao (`student_pack/`), đặt toàn bộ mã nguồn trong thư mục `src/tinh-nang/` này.
3. Hướng dẫn chạy **≤ 5 dòng lệnh** (ghi vào cả đây và mục cuối của `ket-qua/cvat_features.md`).
4. Có **ít nhất 1 con số đo hiệu quả thực tế** (ví dụ: quét 5 sequence × 60 frame phát hiện tự động `N` cảnh báo lỗi nhãn / tiết kiệm thời gian so với rà thủ công) và nêu rõ phần đã làm được / chưa làm được.
5. Gửi tóm tắt cho P4 đưa vào **Slide 6** (`ket-qua/present.pdf`) và **demo trực tiếp ≤ 2 phút** khi trình bày.

## Lưu ý kỹ thuật quan trọng
- Có thể import trực tiếp `evalkit` có sẵn ở gốc repo (chỉ dùng chuẩn Python + `numpy`):
  ```python
  from evalkit import SEQS, load_seq, match_all
  from evalkit.episodes import build_episodes
  ```
- **Lưu ý `.gitignore`:** Repo đang ignore `*.json`, `*.csv`, `*.png`, `*.jpg` toàn cục để bảo mật dữ liệu VinFast. Do đó chỉ đặt tệp mã nguồn (`.py`, `.html`, `.js`, `.md`) trong `src/tinh-nang/`, **không** commit dữ liệu đầu ra chứa tọa độ/nhãn VinFast lên Git.

## Cách chạy (≤ 5 dòng — cập nhật khi hoàn thiện script)

```sh
python src/tinh-nang/<ten_script>.py
```
