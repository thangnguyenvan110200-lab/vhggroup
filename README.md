# Website VHG Group

Website tĩnh (HTML, CSS, JavaScript), không cần máy chủ hay cơ sở dữ liệu. Mở `index.html` là xem được.

## Sửa nội dung

1. Sửa chữ trong `content/ho-so-vhg.md` (nội dung từ hồ sơ tập đoàn 2027).
2. Sửa hoặc thêm tin tức trong `content/tin-tuc.json` (bài đầu tiên là tin nổi bật ở Trang chủ).
3. Chạy `python3 tools/build.py` để tạo lại 9 trang HTML.

Không sửa trực tiếp các file `.html`: lần chạy sau sẽ ghi đè.

## Thư mục

- `assets/css/style.css`: màu sắc, bố cục
- `assets/js/main.js`: menu và băng ảnh trang chủ
- `assets/img/`: mỗi ảnh có hai cỡ, `-1920` và `-900`. Thay ảnh bằng cách ghi đè cả hai file cùng tên.
- `tools/build.py`: khung trang, thứ tự các phần, màu từng đơn vị

## Nguồn ảnh

- Logo và chân dung ban lãnh đạo: www.vhg.vn
- Ảnh minh họa: Unsplash (Unsplash License)
- Ảnh tin tức: www.vhg.vn
- Logo đối tác: www.vhg.vn; Amazon, El Corte Inglés, Big Lots từ Wikimedia Commons
- Biểu tượng: Lucide (ISC)
- Phông chữ: Montserrat (SIL Open Font License, xem `assets/fonts/OFL.txt`)
