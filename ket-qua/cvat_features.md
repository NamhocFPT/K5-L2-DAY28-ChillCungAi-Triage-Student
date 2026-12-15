# Tính năng CVAT cần có — Nhóm ChillCungAi (nâng cao, tùy chọn)

- Mã nhóm: `CHILLCUNGAI`
- Phụ trách thực hiện: **Nguyễn Quốc Thắng** (`2A202603158` · P2 — Trưởng phân loại & Phụ trách Phần nâng cao +10đ)

Ít nhất 5 tính năng (**Phần A · +4 điểm**). Mỗi tính năng bắt buộc gắn với một vấn đề cụ thể nhóm đã gặp hôm nay (ghi rõ `sequence`, `track` hoặc `episode`, kèm số liệu từ `metrics_repro.md`, `slices.md` hoặc `triage.json`), nêu rõ hành vi mong muốn trong CVAT (ai bấm gì, thấy gì, khi nào cảnh báo), mức ưu tiên + lý do, và chỉ số đo trước/sau.

> Số liệu: `python -m evalkit --metrics all [--v1]`, `python -m evalkit --episodes all` và `python src/tinh-nang/track_health.py` trên `student_pack/` (5 sequence × 60 frame, 6 816 hộp nhãn, 1 763 track, 1 009 episode). Chỉ ghi số tổng hợp.

| # | Vấn đề (sequence / track / episode, kèm số) | Hành vi mong muốn | Ưu tiên và lý do | Đo trước / sau bằng gì |
| --- | --- | --- | --- | --- |
| 1 | **Kích thước hộp nhãn nhảy giữa frame.** `track_health.py` báo **398** cảnh báo `SIZE` trên 5 sequence, riêng `sequence_01` chiếm **227/398** (57%). `evalkit` ghi **36** episode `size` (`sequence_05`: 15). 7/40 episode trong mẫu là loại `size`. | Khi người gán nhãn kéo/sửa hộp làm `l`, `w` hoặc `h` lệch > 1,3 lần so với frame trước của cùng track, CVAT tô viền cam hộp đó và hiện nút "Lấy kích thước trung vị track" (áp dụng 1 lần bấm). | **Cao** — lỗi nhãn trực tiếp làm hỏng IoU và sinh episode `size`/`miss` giả; sửa rẻ (1 thao tác/hộp). | Số cảnh báo `SIZE` trước/sau đợt sửa (cột `SIZE` của `track_health.py`); số episode `size` phía nhãn của `evalkit --episodes all`. |
| 2 | **Hướng `yaw` lật ~180°.** **137** cảnh báo `YAW` (`sequence_03`: 34, `sequence_02`: 33); `evalkit` ghi **13** episode `yaw` (lệch > 90° giữa nhãn và dự đoán). | Khi `yaw` của hộp đổi > 90° so với frame liền trước cùng track, CVAT hiện mũi tên hướng đỏ và phím tắt "Đảo hướng 180°"; chặn lưu job nếu còn cảnh báo chưa xác nhận. | **Cao** — lật yaw cho IoU BEV gần như không đổi nên khó thấy bằng mắt, nhưng làm sai dự báo quỹ đạo phía sau. | Số cảnh báo `YAW` trước/sau; số episode `yaw` của `evalkit`. |
| 3 | **Hộp nhãn không có điểm LiDAR.** **649/6 816** hộp nhãn có 0 điểm (`sequence_04`: 232, `sequence_03`: 211, `sequence_02`: chỉ 1). **227/724** episode `miss` có `pts_min` = 0 (`sequence_03`: 83/149). | Khi lưu frame, CVAT đếm điểm LiDAR trong từng hộp; hộp 0 điểm hiện biểu tượng "trống" và đưa vào hàng đợi rà soát cuối job. | **Trung bình–Cao** — phân biệt nhãn ma (`LBL`) với vật xa / bị che (`SNS`); phép đo phân biệt cần cho evidence của triage. | Số hộp `EMPTY` trước/sau; tỉ lệ episode `miss` có `pts_min = 0`. |
| 4 | **Track nhãn bị đứt / đổi ID.** **358** cảnh báo `BREAK` (cách ≤ 3 frame, ≤ 3 m sau bù ego), **143** trong đó qua khoảng đứt ego. IDSW gộp tăng từ **49 (v1) lên 94 (v2)**, Frag từ 207 lên 225; `evalkit` ghi **124** episode `id`, 14/40 episode trong mẫu. | Khi một track kết thúc và track cùng class xuất hiện gần đó trong ≤ 3 frame, CVAT vẽ đường nét đứt nối 2 track và nút "Gộp track" (giữ ID cũ). | **Cao** — đổi ID nhãn bị tính oan là IDSW/Frag của mô hình, làm sai kết luận v1 vs v2. | Số cảnh báo `BREAK` trước/sau; IDSW và Frag của `evalkit --metrics all` trước/sau sửa. |
| 5 | **Lỗi dồn quanh khoảng đứt dữ liệu ego.** 12 khoảng đứt ở 4/5 sequence (`sequence_01` không có). **205/1 009** episode nằm cạnh khoảng đứt; riêng `sequence_03` là **95/249** (38%) chỉ với 2 khoảng đứt. 7/40 episode mẫu có `near_gap`. Recall theo lát: xem `slices.md`. | Thanh thời gian CVAT tô đỏ các frame có khoảng đứt ego và ±1 frame quanh đó; tắt nội suy tự động qua khoảng đứt và nhắc người gán nhãn kiểm lại thủ công. | **Trung bình** — không phải lỗi nhãn trực tiếp nhưng nội suy qua khoảng đứt sinh hộp lệch hàng loạt; giúp phân loại `PRC`/`SNS`. | Recall lát "gần khoảng đứt" trong `slices.md` trước/sau; số cảnh báo `BREAK` có `across_gap = True`. |

## Tính năng đã làm (**Phần B · +6 điểm**)

- Tên tính năng: **Kiểm sức khỏe track nhãn** (`track_health.py`) — hiện thực tính năng #1, #2, #3, #4 ở bảng trên: cảnh báo `SIZE`, `YAW`, `EMPTY`, `BREAK` cho từng track nhãn, chỉ dùng `labels.csv` + `support.csv` + `ego.json`.
- Mã nguồn đặt tại: `src/tinh-nang/track_health.py` (kèm `src/tinh-nang/check_triage.py` hỗ trợ T4/T6)
- Cách chạy (tối đa 5 dòng):

```sh
python check_setup.py
python src/tinh-nang/track_health.py
python src/tinh-nang/track_health.py --seq sequence_01 --list
```

- Một con số cho thấy tác dụng: trên 5 sequence (chạy ≈ 1 giây), công cụ đưa ra **1 542** cảnh báo tự động trên 764/1 763 track; người kiểm chỉ cần xem **1 431/6 816 hộp (21,0%)** thay vì rà toàn bộ 6 816 hộp nhãn. Tức **số hộp cần xem giảm 4,8 lần** (theo sequence: 4,1× đến 8,8×). Đây là khối lượng, chưa phải thời gian: chưa bấm giờ so với rà thủ công, và hộp có cảnh báo thường khó hơn hộp thường. Đối chiếu `triage.json`: công cụ có cảnh báo trên 4/4 episode LBL phía nhãn, nhưng cũng trên 13/23 episode MDL, nên đây là công cụ khoanh vùng chứ không tự phân loại. Đối chiếu: **64/133** episode `size/yaw/id` phía nhãn của `evalkit` (48,1%) có cảnh báo cùng track trong ±2 frame.
- Phạm vi đã chạy được & giới hạn chưa làm được:
  - Đã làm: 4 loại cảnh báo; bù chuyển động xe thu khi nối track; đối chiếu với episode `evalkit`; chạy theo 1 hoặc cả 5 sequence; xuất JSON (không commit). Đã kiểm trên gói giả có lỗi cài sẵn: bắt đủ 4/4 loại.
  - Chưa làm: 69/133 episode `size/yaw/id` phía nhãn (51,9%) chưa có cảnh báo đi kèm, vì một phần lỗi nằm ở phía mô hình chứ không ở nhãn; `EMPTY` gộp cả vật ở xa hoặc bị che (`SNS`) với nhãn ma (`LBL`), nên cần xem `dist` trước khi sửa; chưa tích hợp vào giao diện CVAT thật (mới là CLI); ngưỡng 1,3× / 90° / 3 frame / 3 m cố định, chưa hiệu chỉnh theo class; một hộp nhảy rồi trở lại sinh 2 cảnh báo (vào và ra); `BREAK` chỉ gợi ý, chưa tự gộp.
- Trình diễn trực tiếp (live demo ≤ 2 phút, Slide 6 trong `ket-qua/present.pdf`): (1) 20″ nêu vấn đề + 4 loại cảnh báo; (2) 40″ chạy lệnh tóm tắt 5 sequence, chỉ vào con số "hộp cần xem"; (3) 40″ chạy `--seq sequence_01 --list`, mở `error_triage.html` tới 1 episode có cảnh báo trùng; (4) 20″ giới hạn + bước tiếp theo.
