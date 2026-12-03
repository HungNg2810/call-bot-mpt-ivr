# Luồng IVR của Callbot MPT

Sơ đồ luồng IVR: khách gọi hotline, nghe menu (Phím 1 Thuốc, 2 Vaccine, 3 Lab, 4 CSKH), bấm phím hoặc nói. Điểm rẽ vẽ bằng hình thoi, nhánh Có/Không ghi trên mũi tên.

- `index.html`: trang xem sơ đồ (mở trực tiếp bằng trình duyệt)
- `guide.html`: nội dung tab User Guide, gồm ca test ngày/đêm và cách đối soát metric
- `gen.py`: script sinh `index.html`

Sau khi sửa guide hoặc sơ đồ, chạy `python3 gen.py` tại thư mục repo và commit `index.html` cùng source. Mở `#guide` để xem guide hoặc `#tobe` để thử liên kết từ từng tình huống.
