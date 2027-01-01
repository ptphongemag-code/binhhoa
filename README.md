# Thế Giới Di Động Bình Hòa: poster và video Big Deal 2027

Tư vấn hàng cho anh chị công nhân gần nhà. Chương trình 30/12 - 03/01.

## Thành phẩm (`output/`)

- `poster-tgdd-binh-hoa.png`: poster dọc 2160×2700
- `video-tgdd-binh-hoa-v4.mp4`: bản mới nhất, 62 giây, có giọng đọc, lời thoại và nhạc nền
- `video-tgdd-binh-hoa-v3.mp4`: 36 giây, mỗi nhân viên có cảnh hoạt hình tư vấn, chỉ có nhạc
- `video-tgdd-binh-hoa-v2.mp4`: 30 giây, một cảnh hoạt hình chung
- `video-tgdd-binh-hoa.mp4`: bản đầu, 23 giây, không tiếng

## Chỉnh sửa (`src/`)

- `poster.html`: nội dung poster
- `video.py`: các cảnh, chữ và ưu đãi trong video
- `toon.py`: nhân vật hoạt hình và chữ trong khung thoại
- `script.py`: lời đọc và phân vai giọng
- `voice/`: giọng đọc đã tạo sẵn, mỗi câu một file
- `timeline.py`: canh thời gian từng cảnh theo giọng đọc
- `sound.py`: nhạc nền tự soạn và trộn với giọng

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

Mã nguồn hiện tại dựng được poster và video v4. Mã của v3 nằm trong lịch sử commit.

## Đổi lời đọc

Sửa câu trong `script.py`, sửa chữ tương ứng trong `video.py` hoặc `toon.py`, tạo lại câu đó
rồi chạy `./build-video.sh`. Thời gian các cảnh tự co giãn theo giọng mới.

Tải và giải nén hai bộ mô hình (không lưu trong repo vì nặng):

- Giọng: <https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/sherpa-onnx-supertonic-3-tts-int8-2026-05-11.tar.bz2>
- Nhận dạng để kiểm tra: <https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-zipformer-vi-int8-2025-04-20.tar.bz2>

```bash
pip install sherpa-onnx soundfile numpy
```

```bash
python3 voice.py THU_MUC_GIONG THU_MUC_NHAN_DANG hoi1 dap1
```

Muốn dùng giọng người thật: thu từng câu, lưu thành `voice/<mã câu>.flac` rồi dựng lại,
và bỏ dòng "Giọng đọc AI" trong `video.py`.

## Ghi công

Giọng đọc tạo bằng Supertonic 3 của Supertone Inc. (giấy phép mô hình OpenRAIL-M).
Video có ghi "Giọng đọc AI" ở góc trên.
