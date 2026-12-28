"""Lời đọc của video: (mã câu, giọng, lời đọc).

Viết theo cách đọc: số và chữ nước ngoài được phiên âm để máy đọc đúng.
Sửa lời xong thì chạy lại voice.py. Mã câu được video.py dùng để canh thời gian.
"""
# Giọng Supertonic 3: 0-4 là nữ F1-F5, 5-9 là nam M1-M5
VOICES = dict(binhluan=0, phong=8, khuong=5, viet=7, diem=3, chi1=4, anh1=6, chi2=2, anh2=9)

# Câu cần đọc chậm cho khách kịp nhớ
SLOW = {"dc", "sdt"}

LINES = [
    ("mo", "binhluan", "Tan ca rồi, ghé Thế Giới Di Động Bình Hòa nha anh chị ơi! Tụi em tư vấn tận tình."),
    ("gt1", "binhluan", "Máy cũ đừng bỏ, hỏi Phong liền nha!"),
    ("hoi1", "chi1", "Em ơi, máy cũ đổi máy mới được không?"),
    ("dap1", "phong", "Dạ được chị! Trợ giá đến năm triệu nha."),
    ("gt2", "binhluan", "Muốn trả chậm, có Khương, biệt danh Bé Na!"),
    ("hoi2", "anh1", "Còn trả chậm thì sao em?"),
    ("dap2", "khuong", "Dạ anh ơi, không phần trăm lãi suất, trả trước không đồng nha!"),
    ("gt3", "binhluan", "Sắm laptop cho con, gặp Việt, biệt danh Tuấn Trần nha!"),
    ("hoi3", "chi2", "Em ơi, laptop cho con học có giảm không?"),
    ("dap3", "viet", "Dạ, laptop Win đâu giảm thêm đến hai triệu đó chị!"),
    ("gt4", "binhluan", "Đồng hồ, phụ kiện, cứ tìm Diễm, biệt danh Diễm Xưa!"),
    ("hoi4", "anh2", "Đồng hồ, tai nghe có ưu đãi không em?"),
    ("dap4", "diem", "Dạ, đồng hồ, phụ kiện giảm thêm đến hai mươi phần trăm nha!"),
    ("deal", "binhluan", "Ưu đãi lớn chào năm mới, chỉ từ ba mươi tháng mười hai đến ba tháng một!"),
    ("apple", "binhluan", "Sản phẩm Ép-pồ giảm đến ba triệu."),
    ("dt", "binhluan", "Điện thoại, máy tính bảng An-đroi, máy đọc sách, giảm thêm đến mười phần trăm."),
    ("cho", "binhluan", "Tụi em chờ anh chị nha!"),
    ("dc", "binhluan", "Ngã ba Lộ Tẻ, Bình Hòa, An Giang."),
    ("sdt", "binhluan", "Gọi không bảy sáu chín, ba không bảy, năm bảy năm."),
]
