# Tái lập số liệu — Nhóm ChillCungAi

- Mã nhóm: `CHILLCUNGAI`
- Phụ trách chính: **Đỗ Hoàng Anh** (`2A202603187` · P1 — Trưởng đánh giá)

Lệnh đã chạy (dán nguyên văn):

```sh
python -m evalkit --metrics all --v1
python -m evalkit --metrics all
```

## Gộp 5 sequence

| Chỉ số | Bản | Đội mô hình công bố | Nhóm đo | Chênh lệch | Tử số / mẫu số | Giải thích chênh lệch |
| --- | --- | --- | --- | --- | --- | --- |
| Recall | v1 | 83,4% | 83,4% | 0,0 điểm | 5683/6816 | Khớp; phần lệch < 0,05 điểm là do làm tròn |
| Recall | v2 | 79,8% | 79,8% | 0,0 điểm | 5438/6816 | Khớp; phần lệch < 0,05 điểm là do làm tròn |
| Precision | v1 | 96,8% | 96,8% | 0,0 điểm | 5683/5869 | Khớp; phần lệch < 0,05 điểm là do làm tròn |
| Precision | v2 | 95,9% | 95,9% | 0,0 điểm | 5438/5673 | Khớp; phần lệch < 0,05 điểm là do làm tròn |
| IDSW | v1 | 49 | 49 | 0 | số đếm | Khớp; đếm mọi lần đổi pred ID so với lần khớp gần nhất, kể cả qua frame trống |
| IDSW | v2 | 94 | 94 | 0 | số đếm | Khớp; đếm mọi lần đổi pred ID so với lần khớp gần nhất, kể cả qua frame trống |
| Frag | v1 | 207 | 207 | 0 | số đếm | Khớp; số đoạn khớp liên tiếp trừ 1, cộng trên các track nhãn |
| Frag | v2 | 225 | 225 | 0 | số đếm | Khớp; số đoạn khớp liên tiếp trừ 1, cộng trên các track nhãn |

Recall = TP / số hộp nhãn. Precision = TP / số hộp dự đoán. IDSW và Frag là số đếm sự kiện, ghi số đếm và cách đếm vào cột bằng chứng.

## Theo sequence (v1)

| Sequence | Số hộp nhãn | Số hộp dự đoán | TP | Recall | Precision | IDSW | Frag |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sequence_01 | 1662 | 1450 | 1431 | 86,1% | 98,7% | 18 | 57 |
| sequence_02 | 1079 | 987 | 987 | 91,5% | 100,0% | 0 | 26 |
| sequence_03 | 1155 | 1006 | 869 | 75,2% | 86,4% | 12 | 33 |
| sequence_04 | 1422 | 1125 | 1110 | 78,1% | 98,7% | 10 | 50 |
| sequence_05 | 1498 | 1301 | 1286 | 85,8% | 98,8% | 9 | 41 |

## Theo sequence (v2)

| Sequence | Số hộp nhãn | Số hộp dự đoán | TP | Recall | Precision | IDSW | Frag |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sequence_01 | 1662 | 1378 | 1350 | 81,2% | 98,0% | 25 | 62 |
| sequence_02 | 1079 | 941 | 931 | 86,3% | 98,9% | 11 | 32 |
| sequence_03 | 1155 | 969 | 825 | 71,4% | 85,1% | 22 | 34 |
| sequence_04 | 1422 | 1099 | 1071 | 75,3% | 97,5% | 20 | 54 |
| sequence_05 | 1498 | 1286 | 1261 | 84,2% | 98,1% | 16 | 43 |

## Giao thức đã kiểm

- Ngưỡng IoU: BEV IoU ≥ 0,3 *(kiểm tra thêm độ nhạy với `--iou 0.5`)*
- Cách khớp: Tham lam (greedy) theo cặp có IoU cao nhất trước
- Có xét class không: Không xét class (class-agnostic)
- Cách gộp sequence: Cộng tử số và mẫu số của cả 5 sequence rồi mới chia
- Kết quả: cả 8 chỉ số gộp khớp số công bố, nên không cần phép thử nào để giải thích chênh lệch. Các phép thử dưới đây chỉ để xem kết luận có nhạy với giao thức hay không.

## Độ nhạy giao thức (mỗi lần đổi một yếu tố)

| IoU | Recall v1 | Recall v2 | Δ (điểm %) | IDSW v1 | IDSW v2 |
| --- | --- | --- | --- | --- | --- |
| 0,3 | 83,4% (5683/6816) | 79,8% (5438/6816) | -3,6 | 49 | 94 |
| 0,5 | 82,1% (5598/6816) | 78,6% (5359/6816) | -3,5 | 48 | 92 |
| 0,7 | 70,3% (4792/6816) | 66,2% (4509/6816) | -4,2 | 47 | 87 |

- **Ngưỡng IoU:** ở cả ba ngưỡng, v2 đều thấp hơn v1 từ 3,5 đến 4,2 điểm. Kết luận “v2 giảm recall” không phụ thuộc ngưỡng 0,3.
- **Cách đếm IDSW:** với `--consecutive-idsw`, IDSW là 27 (v1) và 51 (v2) thay cho 49 và 94. Số tuyệt đối phụ thuộc cách đếm, nhưng v2 vẫn cao gần gấp đôi v1 (1,89 lần so với 1,92 lần).

## Nhận xét

- Recall giảm 245 hộp khớp trên 6816 hộp nhãn (3,6 điểm). Cả 5 sequence đều giảm, nhiều nhất ở sequence_02 (91,5% → 86,3%), ít nhất ở sequence_05 (85,8% → 84,2%).
- sequence_03 có precision thấp ở **cả hai bản** (86,4% và 85,1%), trong khi 4 sequence còn lại đều từ 97,5% trở lên. Riêng sequence này chiếm 137/186 hộp dự đoán không khớp của v1 và 144/235 của v2. Vì cả hai bản cùng bị, cần kiểm khả năng thiếu nhãn khi phân loại các episode `fp`.

Công cụ AI hỗ trợ viết script và soạn nháp nhận xét từ số tổng hợp. Cách kiểm lại: so bảng gộp và bảng từng sequence với đầu ra của `python -m evalkit --metrics all --json` cho cả hai bản.
