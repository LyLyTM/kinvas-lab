# kinvas-lab

Kiểm chứng số học chính xác (Fraction) các con số được báo cáo về
**Kinvas: Grounding World Action Models with Kinematic Canvases**
(arXiv:2612.44926, Weirong Chen + 10 tác giả, nộp 28/12/2026).
Repo này **không** tái lập Kinvas-WAM, kinematic canvas hay foveation.

## Nguồn số liệu — đọc kỹ

Abstract arXiv chính thức **không có con số kết quả nào**: chỉ nói
Kinvas-WAM cải thiện nhất quán so với baseline RGB-only trên nhiều
benchmark và cạnh tranh với policy SOTA. Mọi con số dưới đây lấy từ
tóm tắt thứ cấp của toàn văn (alphaXiv), **chưa đối chiếu toàn văn gốc**,
nên repo này kiểm tính nhất quán số học của chúng chứ không xác minh
chúng đúng.

Số được báo cáo: RoboLab-120 (120 task × 10 episode) Kinvas-WAM 44,5%
vs RGB-only 27,7%; ablation chỉ condition canvas hiện tại 37,8%, chỉ
predict canvas tương lai 34,8%; robot thật 5 task trung bình 82% vs
39,3%, 27 lượt/phương pháp, điều kiện ban đầu khớp nhau, post-train
trên DROID công khai không demo/fine-tune cho môi trường đích; cube
100/100% vs 80/40%, apple 80/80% vs 80/20% (hai subtask mỗi loại);
canvas làm gấp đôi số visual token so với RGB-only.

## Phát hiện

- **Chỉ một trong bốn số mô phỏng là số nguyên episode:** 1.200 episode
  thì 44,5% = đúng 534 thành công, còn 27,7/37,8/34,8% cho
  332,4/453,6/417,6 — không nguyên. Vậy các % này là trung bình theo
  task (hoặc làm tròn từ mẫu số khác), không phải tỉ lệ gộp thô; và
  khoảng làm tròn của 44,5% chỉ tương thích duy nhất 534/1.200 nếu gộp.
- **Mức tăng mô phỏng:** +16,8 điểm = +60,65% tương đối (168/277),
  cắt 23,24% phần thất bại (168/723). Vẫn còn 55,5% thất bại — hơn
  nửa số episode hỏng ngay ở cấu hình tốt nhất được báo cáo.
- **Ablation dưới cộng tính:** condition đơn lẻ +10,1 điểm, predict
  đơn lẻ +7,1, tổng 17,2 > kết hợp 16,8 — chồng lấp 0,4 điểm. Hai
  thành phần không độc lập; condition đóng góp nhiều hơn predict
  (10,1 vs 7,1) nhưng abstract/tóm tắt không cho phương sai nên 0,4
  điểm chồng lấp có thể nằm trong nhiễu.
- **Robot thật tăng gấp ~2,54 lần mức tăng mô phỏng theo điểm:**
  +42,7 điểm (82 vs 39,3), tỉ lệ 820/393 ≈ 2,09×, cắt 70,35% thất
  bại (427/607). Nhưng hai bộ số đo trên task khác nhau (120 task mô
  phỏng vs 5 task thật chọn lọc), nên "thật tốt hơn mô phỏng" không
  suy ra được — baseline thật (39,3%) cũng cao hơn baseline mô phỏng
  (27,7%).
- **27 lượt không khớp % nguyên:** 82% của 27 = 22,14 và 39,3% của
  27 = 10,611 — không nguyên, nên 82/39,3 là trung bình theo task với
  số lượt/task không đều, hoặc 27 là tổng khác cách hiểu. Mẫu số thật
  từng task không rõ từ tóm tắt; Wilson đồ chơi với số nguyên gần
  nhất 22/27 vs 11/27 cho khoảng rộng [63,3; 91,8] vs [24,5; 59,3] — vừa tách nhau ở số nguyên gần nhất, đổi một lượt là chạm nhau.
- **Cube/apple đẹp hơn trung bình chung:** trọng số đều đồ chơi, bốn
  subtask cube+apple cho Kinvas 90% vs RGB 55% — cao hơn trung bình
  5 task 82/39,3, hàm ý các task còn lại kéo trung bình xuống (đồ
  chơi: nếu cube+apple là 2/5 trọng số ở 90% thì phần còn lại trung
  bình 230/3 ≈ 76,7%). Các % subtask đều là bội của 20, tương thích
  mẫu số 5 lượt/subtask — rất nhỏ.
- **Chi phí token gấp đôi:** canvas nhân đôi visual token. Thành công
  trên mỗi đơn vị token đồ chơi: 44,5/2 = 22,25 < 27,7 của RGB-only —
  theo thước đo này kém hiệu quả hơn; đổi lại +16,8 điểm tuyệt đối.
  Latency/chi phí suy luận thật không được tóm tắt nêu, nên không kết
  luận được đánh đổi có đáng hay không.
- **Điều kiện tiên quyết không miễn phí:** phương pháp cần mô hình
  robot đã biết (URDF/động học) và hiệu chuẩn camera; tóm tắt ghi
  khôi phục camera ngoài là giới hạn. Zero-shot ở đây nghĩa là không
  demo cho task đích, nhưng vẫn post-train trên DROID và cần tri thức
  hình học chính xác của robot đích.

## Chạy

```bash
python3 -m unittest discover -s tests -v
python3 benchmarks/bench.py
```

Thư viện chuẩn thuần, không phụ thuộc ngoài.

*English summary: exact-arithmetic audit of reported Kinvas-WAM numbers
(arXiv:2612.44926). The abstract itself has no numbers; figures come from
a secondary full-text summary and are checked for consistency only —
only 44.5% is an integer count out of 1,200 episodes, the ablation is
sub-additive by 0.4 points, and the real-robot 82/39.3% cannot be raw
counts out of 27 trials.*
