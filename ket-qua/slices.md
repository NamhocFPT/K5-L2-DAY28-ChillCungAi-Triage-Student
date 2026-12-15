# Cắt lát — Nhóm ChillCungAi

- Mã nhóm: `CHILLCUNGAI`
- Phụ trách chính: **Đỗ Hoàng Anh** (`2A202603187` · P1 — Trưởng đánh giá)

Mỗi ô recall ghi cả tỉ lệ và tử số / mẫu số, ví dụ `71,2% (412/579)`. Lát có mẫu số dưới 30 thì ghi rõ là ít mẫu. Dùng cùng điều kiện lọc hộp nhãn cho v1 và v2. Một hộp được tính vào tử số khi `lab_match >= 0`. Xem ví dụ ở mục 5 của `docs/lab-day28.html`.

| Lát | Định nghĩa | Recall v1 (a/b) | Recall v2 (a/b) | Δ (điểm %) | Nhận xét |
| --- | --- | --- | --- | --- | --- |
| Tất cả | mọi hộp nhãn | 83,4% (5683/6816) | 79,8% (5438/6816) | -3,6 | Mất 245 hộp khớp |
| Khoảng cách 0–10 m | `hypot(x, y) < 10` | 92,3% (492/533) | 91,2% (486/533) | -1,1 | Giảm ít |
| Khoảng cách 10–30 m | `10 <= hypot(x, y) < 30` | 86,9% (2121/2441) | 79,9% (1950/2441) | -7,0 | Giảm mạnh nhất theo khoảng cách, nhưng 155/171 hộp mất là class 5 |
| Khoảng cách ≥ 30 m | `hypot(x, y) >= 30` | 79,9% (3070/3842) | 78,1% (3002/3842) | -1,8 | Giảm ít dù ở xa hơn, nên khoảng cách không phải lý do chính |
| Class 1 | `cls == 1` | 82,8% (3808/4597) | 82,4% (3787/4597) | -0,5 | Gần như không đổi |
| Class 2 | `cls == 2` | 91,0% (202/222) | 91,0% (202/222) | +0,0 | Không đổi |
| Class 3 | `cls == 3` | 80,6% (125/155) | 80,6% (125/155) | +0,0 | Recall không đổi, nhưng **che một lỗi kích thước của v2** (xem mục riêng bên dưới) |
| Class 4 | `cls == 4` | 83,9% (1107/1320) | 82,8% (1093/1320) | -1,1 | Giảm ít |
| Class 5 | `cls == 5` | 84,5% (441/522) | 44,3% (231/522) | -40,2 | **Lát làm thay đổi kết luận:** chiếm 210/245 hộp mất (85,7%) |
| 0 điểm LiDAR | `n_points == 0`, `src=label` | 7,1% (46/649) | 6,9% (45/649) | -0,2 | Thấp ở cả hai bản |
| < 8 điểm LiDAR (gồm 0) | `n_points < 8`, `src=label` | 8,2% (73/888) | 8,0% (71/888) | -0,2 | Thấp ở cả hai bản; chỉ góp 2 hộp vào mức giảm |
| ≥ 8 điểm LiDAR | `n_points >= 8`, `src=label` | 94,6% (5610/5928) | 90,5% (5367/5928) | -4,1 | Chứa 243/245 hộp mất: v2 sót những hộp có đủ điểm |
| Vị trí đầu sequence | frame 0–19 | 88,0% (2427/2758) | 83,8% (2310/2758) | -4,2 | Giảm tương tự mức chung |
| Vị trí giữa sequence | frame 20–39 | 83,2% (1808/2174) | 79,2% (1722/2174) | -4,0 | Giảm tương tự mức chung |
| Vị trí cuối sequence | frame 40–59 | 76,9% (1448/1884) | 74,6% (1406/1884) | -2,2 | Recall thấp nhất ở cả hai bản, nhưng mức giảm nhỏ nhất |
| Gần khoảng đứt (2 frame mỗi bên) | 2 frame trước và 2 frame sau mỗi khoảng đứt | 89,9% (968/1077) | 85,7% (923/1077) | -4,2 | Recall **cao hơn** vùng xa khoảng đứt ở cả hai bản |
| Xa khoảng đứt | các frame còn lại | 82,2% (4715/5739) | 78,7% (4515/5739) | -3,5 | Chứa 200/245 hộp mất |
| Gần xe < 30 m, ≥ 8 điểm, xa khoảng đứt | lát nhóm tự chọn: loại bớt ảnh hưởng của cảm biến và khoảng đứt | 96,7% (2148/2222) | 90,1% (2001/2222) | -6,6 | Vẫn giảm 6,6 điểm |

Các lát chồng nhau nên không cộng số hộp mất giữa các nhóm lát.

## Lát nào suy giảm nhiều nhất từ v1 sang v2?

**Class 5**, từ 84,5% (441/522) xuống 44,3% (231/522), tức giảm 40,2 điểm. Class này chỉ chiếm 522/6816 hộp nhãn (7,7%) nhưng góp 210/245 hộp mất (85,7%).

| Kiểm tra | Recall v1 (a/b) | Recall v2 (a/b) | Đọc kết quả |
| --- | --- | --- | --- |
| Bỏ class 5 ra | 83,3% (5242/6294) | 82,7% (5207/6294) | Mức giảm chung chỉ còn 0,6 điểm |
| Class 5, ≥ 8 điểm | 94,5% (433/458) | 49,1% (225/458) | Đủ điểm mà v2 vẫn sót, nên thiếu điểm không giải thích được |
| Class 5, 0–10 m | 92,9% (13/14) · ít mẫu | 92,9% (13/14) · ít mẫu | Chưa đủ mẫu để kết luận |
| Class 5, 10–30 m | 91,2% (196/215) | 19,1% (41/215) | Giảm mạnh nhất |
| Class 5, ≥ 30 m | 79,2% (232/293) | 60,4% (177/293) | Giảm ít hơn dù ở xa hơn |

Class 5 giảm ở cả 5 sequence. Hộp class 5 có kích thước trung vị 0,8 × 0,8 × 1,7 m.

So trên **cùng hộp nhãn**: 5438 hộp cả hai bản khớp, 245 hộp chỉ v1 khớp, 0 hộp chỉ v2 khớp, 1133 hộp cả hai bỏ sót. Nhãn và điểm LiDAR dùng cho hai bản là như nhau, nên phần chênh 245 hộp nghiêng về **MDL**, trái với kết luận của đội mô hình rằng nguyên nhân là nhãn. Giới hạn: một số nhãn trong 245 hộp này vẫn có thể sai, cần kiểm ở T4.

## Lỗi mà recall ở IoU 0,3 không thấy: class 3 bị vẽ ngắn

Ở IoU 0,3, recall class 3 của hai bản bằng nhau. Khi nâng ngưỡng, v2 mất hết:

| Ngưỡng IoU | Recall class 3, v1 (a/b) | Recall class 3, v2 (a/b) |
| --- | --- | --- |
| 0,3 | 80,6% (125/155) | 80,6% (125/155) |
| 0,5 | 80,6% (125/155) | 78,1% (121/155) |
| 0,7 | 80,0% (124/155) | 0,0% (0/155) |

Trên 125 hộp class 3 đã khớp, chiều dài dự đoán của v2 có trung vị bằng 0,62 lần nhãn, và cả 125/125 hộp lệch quá 1,3 lần. Với v1, trung vị là 1,00 và không hộp nào lệch quá 1,3 lần. Chiều rộng và chiều cao của v2 vẫn đúng (trung vị 1,00 và 1,01). Nhãn dùng cho hai bản là như nhau, nên lỗi này nghiêng rõ về **MDL**. Kết quả trái với nhận định “ổn định hơn ở xe lớn” trong báo cáo của đội mô hình.

## Lát nào có recall thấp ở cả hai bản (khả năng không phải do mô hình)?

**Hộp có dưới 8 điểm LiDAR:** 8,2% (73/888) ở v1 và 8,0% (71/888) ở v2. Lát này chiếm 815/1133 hộp mà cả hai bản cùng bỏ sót (71,9%), trong đó 603 hộp không có điểm nào. Hai giả thuyết còn lại:

- **SNS:** vật có thật nhưng xa, bị che hoặc mất điểm.
- **LBL hoặc PRC:** hộp nhãn đặt ở nơi không có vật, hoặc lệch frame.

Phép đo phân biệt: xem số điểm trong hộp của cùng track ở các frame trước và sau, và xem cụm điểm có nằm lệch bên cạnh hộp không.

## Phân tích theo thời gian trong sequence

| Sequence | Vị trí |
| --- | --- |
| sequence_01 | không có |
| sequence_02 | 27→28, 48→49, 51→52 |
| sequence_03 | 4→5, 20→21 |
| sequence_04 | 3→4, 6→7 |
| sequence_05 | 2→3, 19→20, 25→26, 28→29, 35→36 |

| Sequence | Đầu v1 | Đầu v2 | Giữa v1 | Giữa v2 | Cuối v1 | Cuối v2 |
| --- | --- | --- | --- | --- | --- | --- |
| sequence_01 | 91,8% (458/499) | 87,2% (435/499) | 92,4% (427/462) | 85,7% (396/462) | 77,9% (546/701) | 74,0% (519/701) |
| sequence_02 | 90,8% (505/556) | 84,9% (472/556) | 92,6% (299/323) | 88,2% (285/323) | 91,5% (183/200) | 87,0% (174/200) |
| sequence_03 | 93,5% (458/490) | 88,0% (431/490) | 59,3% (181/305) | 54,4% (166/305) | 63,9% (230/360) | 63,3% (228/360) |
| sequence_04 | 74,1% (401/541) | 70,1% (379/541) | 74,7% (426/570) | 72,3% (412/570) | 91,0% (283/311) | 90,0% (280/311) |
| sequence_05 | 90,0% (605/672) | 88,2% (593/672) | 92,4% (475/514) | 90,1% (463/514) | 66,0% (206/312) | 65,7% (205/312) |

- **Khoảng đứt không giải thích được mức giảm chung.** Vùng gần khoảng đứt có recall cao hơn vùng xa ở cả v1 (89,9% so với 82,2%) và v2 (85,7% so với 78,7%), và mức giảm v1 → v2 gần nhau (4,2 và 3,5 điểm).
- **sequence_03, frame 22–26:** v2 sót 85/91 hộp, v1 cũng sót 85/91, và 74/91 hộp có dưới 8 điểm. Đoạn này bắt đầu ngay sau khoảng đứt 20→21, một frame sau frame 21 vẫn bình thường (v1 sót 2/53). Giả thuyết: PRC, SNS hoặc nhãn kéo dài quá lúc vật còn điểm. Riêng frame 22 có 8 hộp từ 8 điểm trở lên mà v1 vẫn sót, nên cần kiểm thêm lệch frame.
- **sequence_04, frame 18–24:** v1 sót 141/333 hộp, v2 sót 152/333, và 148/333 hộp có dưới 8 điểm. Đoạn này xa khoảng đứt gần nhất (6→7) và recall phục hồi ở frame 25 (cả hai bản sót 1/32), nên nghiêng về SNS.
- **sequence_05, frame 45–47:** cả hai bản cùng sót 46/77 hộp, 49/77 hộp có dưới 8 điểm. Đoạn này xa khoảng đứt gần nhất (35→36), nên nghiêng về SNS.
- Vì cả hai bản cùng sót, ba đoạn trên kéo recall chung xuống nhưng hầu như **không** tạo ra chênh lệch v1 → v2.

Các mã nguyên nhân ở đây là giả thuyết từ số tổng hợp. Mã cuối cùng dựa trên bằng chứng từng episode ở T4.

Công cụ AI hỗ trợ viết script và soạn nháp nhận xét từ số tổng hợp. Cách kiểm lại: script được thử trên dữ liệu giả có đáp án biết trước (19 phép đối chiếu đều khớp), và tổng TP khớp với `evalkit`.
