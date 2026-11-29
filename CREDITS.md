# Nguồn tài nguyên & Ghi công (Credits)

Ứng dụng **Bảo Long Thám Hiểm Tiếng Việt** được xây dựng dành riêng cho bé tự học **100% cục bộ / offline**, không quảng cáo, không thu thập hay theo dõi dữ liệu người dùng.

## 1. Giọng đọc tự nhiên (Offline MP3)
- **Tiếng Việt:** Microsoft Edge Neural TTS (`vi-VN-HoaiMyNeural`, `vi-VN-NamMinhNeural`).
- **Tiếng Nhật:** Microsoft Edge Neural TTS (`ja-JP-NanamiNeural`, `ja-JP-KeitaNeural`).
- **Tiếng Anh:** Microsoft Edge Neural TTS (`en-US-JennyNeural`, `en-US-AndrewNeural`).

## 2. Bảng nguồn hình ảnh minh họa (`images/`)
| Nhóm tệp | Số lượng | Phân loại & Nguồn gốc | Phạm vi sử dụng |
| :--- | :---: | :--- | :--- |
| `images/icons/icon-*.png` | 2 | Biểu tượng SVG/PNG tự thiết kế cho ứng dụng | Minh họa & PWA offline gia đình |
| `images/science/asagao_*.svg`, `sc_topic_4..6.svg` | 8 | Tranh vector SVG vẽ mới trong dự án | Tài nguyên nội bộ dự án (MIT) |
| `images/ethics/eth_4..6,9..12.svg`, `sit_*.svg` | 11 | Tranh vector SVG vẽ mới minh họa tình huống Lớp 1 | Tài nguyên nội bộ dự án (MIT) |
| `images/stories/ja_story_3..6,10.svg`, `vn_story_2..6.svg` | 10 | Tranh vector SVG tự vẽ theo truyện dân gian / bài thơ | Tài nguyên nội bộ dự án (MIT) |
| `images/dinos/*.jpg`, `images/dragons/*.jpg`, `images/vehicles/*.jpg`, `eth_1..3,7,8.jpg`, `sc_topic_1..3.jpg`, `ja_story_1,2,7,8,9.jpg`, `vn_story_1.jpg` | 39 | Ảnh sưu tầm minh họa giáo dục & ảnh chụp mô hình/đồ vật | Dùng nội bộ gia đình phi thương mại *(không phân phối lại cho mục đích thương mại)* |

## 3. Nội dung truyện đọc Tiếng Nhật 小1 & Tiếng Việt Lớp 1
- **10 truyện Tiếng Nhật (`JA_STORIES_DATA`):** được **viết lại tóm tắt bằng câu ngắn song ngữ Nhật – Việt** dành cho bé 6 tuổi từ các truyện cổ tích dân gian (Củ Cải Khổng Lồ / *おおきなかぶ*, Momotaro / *ももたろう*, Chuột Đô Vật / *ねずみのすもう*, Khỉ Và Cua / *さるかにがっせん*) và mô phỏng chủ đề quen thuộc chương trình Tiểu học Nhật Bản (*くじらぐも*, *たぬきの糸車*, *ずうっとずっと大すきだよ*, *おてがみ*, *じどう車くらべ*, *どうぶつの赤ちゃん*). Không sao chép nguyên văn sách giáo khoa bản quyền.
- **Thứ tự nét Kanji chuẩn MEXT:** dữ liệu hoạt họa thứ tự nét cơ bản được số hóa chuẩn theo quy tắc nét viết Tiểu học Nhật Bản (từ trên xuống dưới, từ trái sang phải).

## 4. Phông chữ & Kết nối ngoài (tùy chọn của Phụ huynh)
- **Phông chữ:** Google Fonts `Nunito` và `Quicksand` (tự động fallback về phông hệ thống khi ngoại tuyến).
- **Video YouTube (tùy chọn):** ứng dụng chỉ tải iframe `youtube-nocookie.com` (`referrerpolicy="no-referrer"`) khi người lớn chủ động mở khóa **Góc Phụ Huynh**, dán link YouTube và bấm phát trực tuyến. Video MP4/WebM tải lên từ máy được lưu cục bộ 100% trong IndexedDB.
