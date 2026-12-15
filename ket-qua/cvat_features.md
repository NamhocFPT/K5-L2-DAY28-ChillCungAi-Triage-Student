# Tính năng CVAT cần có — Nhóm ChillCungAi (nâng cao, tùy chọn)

- Mã nhóm: `CHILLCUNGAI`
- Phụ trách thực hiện: **Nguyễn Quốc Thắng** (`2A202603158` · P2 — Trưởng phân loại & Phụ trách Phần nâng cao +10đ)

Ít nhất 5 tính năng (**Phần A · +4 điểm**). Mỗi tính năng bắt buộc gắn với một vấn đề cụ thể nhóm đã gặp hôm nay (ghi rõ `sequence`, `track` hoặc `episode`, kèm số liệu từ `metrics_repro.md`, `slices.md` hoặc `triage.json`), nêu rõ hành vi mong muốn trong CVAT (ai bấm gì, thấy gì, khi nào cảnh báo), mức ưu tiên + lý do, và chỉ số đo trước/sau.

> Ô có `‹…›` là chỗ điền số thật sau khi chạy `evalkit` / `track_health.py` và xong `triage.json`. Không để trống khi nộp.

| # | Vấn đề (sequence / track / episode, kèm số) | Hành vi mong muốn | Ưu tiên và lý do | Đo trước / sau bằng gì |
| --- | --- | --- | --- | --- |
| 1 | **Kích thước hộp nhãn nhảy giữa frame.** `track_health.py` báo ‹N› cảnh báo `SIZE` trên 5 sequence; ví dụ episode `‹0X-size-L…-…›` (`lab_size_jump` = ‹…› m², l×w×h ‹…› → ‹…›), triage gán `LBL` ‹a›/‹b› episode `size`. | Khi người gán nhãn kéo/sửa hộp làm `l`, `w` hoặc `h` lệch > 1,3 lần so với frame trước của cùng track, CVAT tô viền cam hộp đó và hiện nút "Lấy kích thước trung vị track" (áp dụng 1 lần bấm). | **Cao** — lỗi nhãn trực tiếp làm hỏng IoU và sinh episode `size`/`miss` giả; sửa rẻ (1 thao tác/hộp). | Số cảnh báo `SIZE` trước/sau đợt sửa (cột `SIZE` của `track_health.py`); số episode `size` phía nhãn của `evalkit --episodes all`. |
| 2 | **Hướng `yaw` lật ~180°.** ‹N› cảnh báo `YAW`; ví dụ `‹0X-yaw-L…-…›` có `lab_yaw_jump` = ‹…›°. | Khi `yaw` của hộp đổi > 90° so với frame liền trước cùng track, CVAT hiện mũi tên hướng đỏ và phím tắt "Đảo hướng 180°"; chặn lưu job nếu còn cảnh báo chưa xác nhận. | **Cao** — lật yaw cho IoU BEV gần như không đổi nên khó thấy bằng mắt, nhưng làm sai dự báo quỹ đạo phía sau. | Số cảnh báo `YAW` trước/sau; số episode `yaw` của `evalkit`. |
| 3 | **Hộp nhãn không có điểm LiDAR.** ‹N› hộp `EMPTY` (0 điểm) trên ‹M› track; ví dụ `‹0X-miss-L…-…›` có `pts_min` = 0, `dist` = ‹…› m. | Khi lưu frame, CVAT đếm điểm LiDAR trong từng hộp; hộp 0 điểm hiện biểu tượng "trống" và đưa vào hàng đợi rà soát cuối job. | **Trung bình–Cao** — phân biệt nhãn ma (`LBL`) với vật xa / bị che (`SNS`); phép đo phân biệt cần cho evidence của triage. | Số hộp `EMPTY` trước/sau; tỉ lệ episode `miss` có `pts_min = 0`. |
| 4 | **Track nhãn bị đứt / đổi ID.** ‹N› cảnh báo `BREAK` (cách ≤ 3 frame, ≤ 3 m sau bù ego), ‹K› trong đó qua khoảng đứt ego; ví dụ `‹0X-id-…›`; IDSW gộp v2 = ‹…› (`metrics_repro.md`). | Khi một track kết thúc và track cùng class xuất hiện gần đó trong ≤ 3 frame, CVAT vẽ đường nét đứt nối 2 track và nút "Gộp track" (giữ ID cũ). | **Cao** — đổi ID nhãn bị tính oan là IDSW/Frag của mô hình, làm sai kết luận v1 vs v2. | Số cảnh báo `BREAK` trước/sau; IDSW và Frag của `evalkit --metrics all` trước/sau sửa. |
| 5 | **Lỗi dồn quanh khoảng đứt dữ liệu ego.** `slices.md`: recall ở frame gần khoảng đứt = ‹a/b› so với ‹c/d› phần còn lại; ‹N›/40 episode mẫu có `near_gap`. | Thanh thời gian CVAT tô đỏ các frame có khoảng đứt ego và ±1 frame quanh đó; tắt nội suy tự động qua khoảng đứt và nhắc người gán nhãn kiểm lại thủ công. | **Trung bình** — không phải lỗi nhãn trực tiếp nhưng nội suy qua khoảng đứt sinh hộp lệch hàng loạt; giúp phân loại `PRC`/`SNS`. | Recall lát "gần khoảng đứt" trong `slices.md` trước/sau; số cảnh báo `BREAK` có `across_gap = True`. |

## Tính năng đã làm (**Phần B · +6 điểm**)

- Tên tính năng: **Kiểm sức khỏe track nhãn** (`track_health.py`) — hiện thực tính năng #1, #2, #3, #4 ở bảng trên: cảnh báo `SIZE`, `YAW`, `EMPTY`, `BREAK` cho từng track nhãn, chỉ dùng `labels.csv` + `support.csv` + `ego.json`.
- Mã nguồn đặt tại: `src/tinh-nang/track_health.py` (kèm `src/tinh-nang/check_triage.py` hỗ trợ T4/T6)
- Cách chạy (tối đa 5 dòng):

```sh
python check_setup.py
python src/tinh-nang/track_health.py
python src/tinh-nang/track_health.py --seq sequence_01 --list
```

- Một con số cho thấy tác dụng: trên 5 sequence, công cụ đưa ra ‹N› cảnh báo tự động; người kiểm chỉ cần xem **‹x›/‹y› hộp (‹z›%)** thay vì rà toàn bộ ‹y› hộp nhãn; ‹h›/‹e› episode `size/yaw/id` phía nhãn của `evalkit` có cảnh báo cùng track trong ±2 frame.
- Phạm vi đã chạy được & giới hạn chưa làm được:
  - Đã làm: 4 loại cảnh báo; bù chuyển động xe thu khi nối track; đối chiếu với episode `evalkit`; chạy theo 1 hoặc cả 5 sequence; xuất JSON (không commit). Đã kiểm trên gói giả có lỗi cài sẵn: bắt đủ 4/4 loại.
  - Chưa làm: chưa tích hợp vào giao diện CVAT thật (mới là CLI); ngưỡng 1,3× / 90° / 3 frame / 3 m cố định, chưa hiệu chỉnh theo class; một hộp nhảy rồi trở lại sinh 2 cảnh báo (vào và ra); `BREAK` chỉ gợi ý, chưa tự gộp.
- Trình diễn trực tiếp (live demo ≤ 2 phút, Slide 6 trong `ket-qua/present.pdf`): (1) 20″ nêu vấn đề + 4 loại cảnh báo; (2) 40″ chạy lệnh tóm tắt 5 sequence, chỉ vào con số "hộp cần xem"; (3) 40″ chạy `--seq sequence_01 --list`, mở `error_triage.html` tới 1 episode có cảnh báo trùng; (4) 20″ giới hạn + bước tiếp theo.
