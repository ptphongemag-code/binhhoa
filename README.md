# Thế Giới Di Động Bình Hòa: poster và video Big Deal 2027

Tư vấn hàng cho anh chị công nhân gần nhà. Chương trình 30/12 - 03/01.

## Thành phẩm (`output/`)

- `poster-tgdd-binh-hoa.png`: poster dọc 2160×2700
- `video-tgdd-binh-hoa-v3.mp4`: bản mới nhất, 36 giây, mỗi nhân viên có cảnh hoạt hình tư vấn
- `video-tgdd-binh-hoa-v2.mp4`: 30 giây, một cảnh hoạt hình chung
- `video-tgdd-binh-hoa.mp4`: bản đầu, 23 giây, không tiếng

## Chỉnh sửa (`src/`)

- `poster.html`: nội dung poster
- `video.py`: các cảnh, chữ và ưu đãi trong video
- `toon.py`: nhân vật hoạt hình và lời thoại
- `music.py`: nhạc nền tự tạo

Cần Node.js, Playwright (kèm Chromium), Python có numpy, và ffmpeg.

```bash
cd src && npm install
```

```bash
node render-poster.js
```

```bash
./build-video.sh
```

Mã nguồn dựng được poster và video v3. Video bản đầu và v2 chỉ lưu file thành phẩm.
