# 🔄 Feedback Bản Cập Nhật — "Bảo Long Thám Hiểm Tiếng Việt"

> **Bản được đánh giá:** commit `4f3b9cd` (28/11/2026), 33 commit — **8 commit mới** so với bản `2d07f96` đã đánh giá trước
> **Ngày đánh giá:** 29/11/2026
> **Thay đổi:** +17.191 / −1.486 dòng; thêm `learning_plus.js`, `living_media.js`, `story_scenes.js`, `dino_dragon_games.js`, `sw.js`, `manifest.webmanifest`, `LICENSE`, `CREDITS.md`, `tools/`

---

## 0. Cách kiểm tra & giới hạn

**Đã làm trên mã nguồn thật** (clone từ GitHub):
- `node --check` cho 16 file JS; quét tĩnh (trùng tên toàn cục, ID, handler `onclick`, tài nguyên, key audio, sha256 giọng Nam/Nữ).
- Chạy trang trong **jsdom** (trình duyệt giả lập, canvas/audio là bản giả): nạp trang, bấm qua 24 chế độ và hàng trăm nút, chạy thử ván đua ở 3 chế độ, chạy thử bộ Leitner, chạy `tools/audit.py` của dev.
- Đối chiếu dữ liệu: nhãn UI ↔ độ dài dữ liệu, 36 câu giải mã ↔ danh sách vần của từng bài.

**Chưa làm được:** chạy trên trình duyệt/iPad thật; nghe chất lượng ~4.500 file MP3; nhìn giao diện bằng mắt; quan sát bé dùng thật; kiểm tra đáp án của toàn bộ quiz Khoa học/Đạo đức/Nghệ thuật/Anh/Nhật. **"0 lỗi" trong jsdom không có nghĩa là hiển thị đúng.**

---

## 1. Kết luận

**Đây là một bước tiến rất lớn.** Dev đã xử lý hầu hết các lỗi tôi nêu ở bản trước và còn triển khai nhiều đề xuất phát triển (Leitner, câu giải mã, đua 3 chặng có cổng chữ, khu phụ huynh, PWA, giọng ghi âm của gia đình). Không có lỗi làm app hỏng: 16/16 file qua `node --check`, nạp trang và bấm qua mọi chế độ không phát sinh lỗi JS.

Vấn đề còn lại tập trung ở **bốn nhóm**: (1) **cách thưởng sao** vẫn còn một lỗ hổng mới, (2) **service worker** có hai điểm làm yếu khả năng chạy offline, (3) **nội dung "câu giải mã"** chưa thật sự giải mã được theo từng bài, (4) **game đua** quá dễ thắng.

| Hạng mục | Bản trước | Bản này | Nhận xét |
| :--- | :---: | :---: | :--- |
| Độ phủ & chiều sâu nội dung | 9 | **9.5** | +10 truyện Nhật, 36 câu giải mã, 4 mini-game, Story Theater |
| Thiết kế sư phạm | 8 | **8.5** | Có ôn tập ngắt quãng, nhưng câu giải mã chưa chặt (mục 3.3) |
| Âm thanh | 8 | **9** | 0 file trùng giọng, 0 file mồ côi, mở khoá iOS đúng cách |
| UX / giao diện | 7.5 | **8** | Đua dài và có cổng chữ; nhãn đã đúng; đã tôn trọng `prefers-reduced-motion` |
| Kỹ thuật & bảo trì | 6 | **7** | 528 khai báo toàn cục không trùng, có `tools/audit.py`; còn 50 shuffle thiên lệch |
| Chất lượng kiểm thử | 5.5 | **7** | Có audit tự động; vẫn chưa có test hành vi (thưởng sao, đua) |
| Pháp lý / bản quyền | 5 | **6.5** | Có `LICENSE` + `CREDITS.md`; ảnh vẫn chưa ghi nguồn cụ thể |
| **Tổng thể (tham khảo)** | **≈ 7.3** | **≈ 8.0** | Điểm mang tính chủ quan, để so sánh giữa hai bản |

---

## 2. Các vấn đề cũ: đã sửa chưa?

| Vấn đề ở bản trước | Trạng thái | Bằng chứng |
| :--- | :---: | :--- |
| Đua: thưởng 16–23 ⭐/ván, không bấm vẫn được thưởng | ✅ Đã sửa | Đo lại: **2–3 ⭐/ván**, trần 25 ⭐/ngày (`awardStars`, `app.js:171-176`); ván dài **47–67 giây** (trước ~6 giây) |
| Thiếu `LICENSE` / nguồn | 🟡 Sửa một phần | Có MIT + `CREDITS.md`, nhưng ảnh chỉ ghi "ảnh sưu tầm" (mục 3.6) |
| Audio iOS: `play()` ngoài cú chạm | ✅ Đã sửa | `speech.js`: một `Audio` dùng chung, mở khoá bằng WAV im lặng ở lần chạm đầu, xử lý `NotAllowedError` + thông báo. **Vẫn cần test iPad thật** |
| Nhãn UI lệch dữ liệu | ✅ Đã sửa | "64 từ", "8 món rác", "12 bài" đều đúng; các nhãn còn lại đã đối chiếu |
| 43 file MP3 giọng Nam trùng giọng Nữ | ✅ Đã sửa | **0** file trùng sha256 (2.253 nữ + 2.253 nam) |
| Hero thứ 4 của đua không chọn được | ✅ Đã sửa | `arcade.js:226` dùng `forEach` đầy đủ |
| Lỗi resize sidebar | ✅ Đã sửa | `app.js:523-529, 3250-3253` đóng drawer khi đổi mốc màn hình |
| Bộ đệm "LRU" thực ra là FIFO | ✅ Đã sửa | `speech.js:189-206` xoá rồi đặt lại khi truy cập (LRU thật) |
| ~422 file MP3 có thể mồ côi | ✅ Đã xác nhận | `tools/audit.py`: **orphans=0** |
| Không kiểm cú pháp JS | ✅ Đã sửa | 16/16 đạt; audit có bước `node --check` |
| Không có ôn tập ngắt quãng | ✅ Đã làm | `learning_plus.js` (Leitner), nhưng có lỗ hổng thưởng (mục 3.1) |
| Không có khu phụ huynh | ✅ Đã làm | Cổng nhân 7×8, Export/Import có kiểm tra, Reset, Chế độ Tập Trung, giới hạn đua/ngày |
| Xáo trộn `sort(()=>Math.random()-0.5)` thiên lệch | ❌ Còn, **tăng** | **3 → 50 chỗ** (mục 3.7) |
| Hồ sơ nhiều bé | ❌ Chưa | Một hồ sơ duy nhất |
| Nội dung tiếng Nhật: âm ghép, thứ tự nét | 🟡 Một phần | Hiragana có 拗音; Katakana chưa có (`キャ` 0 lần); chưa thấy dữ liệu thứ tự nét |

---

## 3. 🔴 Cần fix (đã xác minh)

### 3.1. Thưởng "Ghi nhớ vững" có thể nhận lặp lại vô hạn — *lỗi kinh tế sao*

**Vị trí:** `learning_plus.js:449` (`recordAnswer`)
```js
if (isCorrect && prevLevel < 3 && existing.level >= 3 ...) awardStars(3, ..., 'mastery');
```
**Đã chạy thử** với một từ: đúng ×3 → mức 3 (+3 ⭐). Rồi **sai → đúng lại**, lặp 3 lần: sao tăng **3 → 6 → 9 → 12** chỉ sau 9 lượt trả lời. Sai rồi làm lại là luồng rất tự nhiên với trẻ, nên đây không phải "gian lận" mà là hành vi bình thường cũng bị thưởng nhiều lần. Trần sao theo ngày chỉ áp dụng cho nguồn `'arcade'`.

**Cách sửa:** lưu mốc thưởng theo từng từ (ví dụ `existing.masteryStarAwarded = true`, hoặc `masteryStarDate`) và chỉ thưởng **một lần** (hoặc một lần mỗi 14 ngày). Nên thêm trần sao ngày cho nguồn `'mastery'` như đã làm cho `'arcade'`.

### 3.2. Service worker làm yếu khả năng chạy offline

Hai điểm trong `sw.js`, **đã xác nhận bằng đọc code, chưa test trên thiết bị**:

1. **Dòng 49:** `if (... req.headers.get('range')) return;` bỏ qua mọi request có `Range`. Thẻ `<audio>` của Safari (iOS/macOS) và nhiều trình duyệt gửi `Range` khi phát. Hệ quả: các file MP3 **không** được phục vụ từ cache khi phát trực tiếp bằng URL; chỉ những key đã được `prefetch` thành `Blob` trong RAM mới phát được khi offline, và bộ nhớ này mất khi tải lại trang.
2. **Dòng 1 và 42:** `CACHE_NAME` chứa số phiên bản (`baolong-v20261128v15`) và khi `activate`, SW **xoá mọi cache khác tên**. Audio/ảnh (~85 MB) lưu **chung** cache với mã nguồn, nên **mỗi lần tăng phiên bản, toàn bộ audio đã tải bị xoá** và phải tải lại.

**Cách sửa:**
- Tách hai cache: `shell-<version>` (mã nguồn, xoá khi đổi bản) và `media-v1` (audio/ảnh, **giữ nguyên** giữa các phiên bản; chỉ đổi tên khi thực sự thay đổi file audio).
- Với audio: hoặc xử lý `Range` trong SW (đọc file từ cache, trả `206`), hoặc để app luôn `fetch()` → `Blob` rồi mới phát (đi qua SW không có `Range`).
- Với mục tiêu "học offline": thêm nút "Tải sẵn để học offline" trong Góc Phụ Huynh (tải theo từng môn, có thanh tiến trình), thay vì chỉ cache khi đã dùng.

### 3.3. "Câu giải mã" chưa thật sự giải mã được theo từng bài — *lỗi nội dung*

Tính năng được thiết kế để bé chỉ gặp các **vần đã học**. Tôi tách vần của từng từ trong 36 câu (`DECODABLE_PHONICS_SENTENCES`, `data.js`) và so với danh sách vần ở **tiêu đề** từng bài. Kết quả: **17 chỗ** dùng vần học ở bài **sau**, ví dụ:

| Câu | Từ | Vần | Học ở bài |
| :--- | :--- | :--- | :---: |
| `decod_1_1` (bài 1): "Bé tập đọc sách." | đọc, sách | `oc`, `ach` | 3 |
| `decod_1_3` (bài 1) | hồng | `ông` | 6 |
| `decod_2_1` (bài 2) | viết | `iêt` | 7 |
| `decod_2_2` (bài 2) | Táo, mận | `ao`, `ân` | 5, 4 |
| `decod_2_3` (bài 2) | trời, Việt | `ơi`, `iêt` | 5, 7 |
| `decod_3_2`, `decod_3_3` (bài 3) | chạy, vàng | `ay`, `ang` | 5, 6 |
| `decod_5_3` (bài 5) | chuối, xoài | `uôi`, `oai` | 8, 9 |
| `decod_7_3` (bài 7) | thuyền | `uyên` | 10 |

**Lưu ý độ tin cậy:** phép kiểm dựa vào tiêu đề bài; nếu bé đã học các vần này ở giai đoạn trước (bảng chữ cái, vần đơn), một số chỗ có thể chấp nhận được. Một số vần phổ biến (`eo, âu, ây, on, ăn, ăm, ơm…`) không nằm trong tiêu đề nhưng có thể đã được dạy; **bạn cần đối chiếu với bộ SGK đang dùng** để chốt.

**Cách sửa:** (1) viết lại các câu bị lệch bằng từ chỉ gồm vần đã học, hoặc chuyển câu sang bài sau; (2) thêm vào `tools/audit.py` một bước kiểm tra tự động "mọi từ trong câu giải mã chỉ dùng vần ≤ bài hiện tại" để lỗi không quay lại khi thêm câu mới.

### 3.4. Quiz Toán "Hình, cm, Giờ & Thứ" chưa ghi nhận đáp án

**Vị trí:** `math.js:1529` và `1585` (hai handler `btn.onclick`). Khác với các game còn lại (đã gọi `recordAnswer`), quiz này không gọi nên **câu sai không vào hàng đợi ôn**. Thêm `window.recordAnswer?.(id, isCorrect, {label, mode:'math'})` ở cả hai nhánh đúng/sai.

---

## 4. 🟠 Cần cải thiện

### 4.1. Game đua quá dễ thắng

Mô phỏng 1 ván/chế độ (mẫu nhỏ, đối thủ ngẫu nhiên nên chỉ mang tính tham khảo):

| Chế độ | Điều khiển | Giây | Hạng | Cổng đúng | ⭐ | 🪙 Xu |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| Xe | không bấm | 67 | **1** | 1/6 | 3 | 52 |
| Xe | giữ tăng tốc | 51 | 1 | 0/6 | 3 | 32 |
| Khủng long | không bấm | 67 | 2 | 1/6 | 2 | 47 |
| Rồng | không bấm | 66 | 2 | 1/6 | 2 | 46 |

Tức **không điều khiển gì vẫn thắng hoặc về nhì và nhận ~50 Xu**. Cổng chữ là phần học nhưng không ảnh hưởng đến thứ hạng; Xu hạng nhất 25 + sao nhặt + cổng đúng ×8, nên bỏ qua cổng chữ vẫn gần như không bị thiệt.

**Đề xuất:**
- Cho tốc độ đối thủ **thích ứng** (bám sát khi bé dẫn xa, nhanh dần khi bé chậm) để ván nào cũng sát nút.
- Tăng hệ số Xu cho **cổng đúng** (ví dụ ×15) và giảm Xu theo hạng, để học trở thành cách kiếm Xu hiệu quả nhất.
- Cổng sai thì **chậm lại + đọc đáp án đúng** (đã có `recordAnswer` cho `gate_*`), để bé học ngay khoảnh khắc sai.
- Đặt trần Xu theo ngày hoặc chi phí nâng cấp tăng dần, tránh "cày Xu" bằng cách chơi lặp.

### 4.2. 50 chỗ xáo trộn thiên lệch

`.sort(() => Math.random() - 0.5)` xuất hiện **50 lần** (app.js 18, math.js 9, english.js 5, dragons.js 4, ethics.js 4, japanese.js 4, …), gồm cả hàm `shuffle()` riêng ở `dino_dragon_games.js:41-43`. Kiểu xáo này không đều (một số thứ tự xuất hiện nhiều hơn hẳn) và hiệu quả kém. Viết **một** hàm Fisher–Yates dùng chung (ví dụ trong `data.js`) và thay toàn bộ.

### 4.3. Ôn tập: số lần sai không "phai" theo thời gian

`learning_plus.js:520`: `list.sort((a, b) => (b.wrong - a.wrong) || (a.level - b.level))`. Vì `wrong` là tổng lịch sử, một từ từng sai nhiều lần luôn đứng đầu danh sách dù đã nhớ tốt (mức 4). Nên ưu tiên theo **mức nhớ và độ trễ hạn** (số ngày quá hạn), dùng `wrong` gần đây thay cho tổng.

### 4.4. Nội dung tiếng Nhật

- **10 truyện Nhật** (khoảng 270–320 ký tự mỗi truyện, 8–9 dòng) dựa trên nhiều tác phẩm còn bản quyền (*くじらぐも*, *たぬきの糸車*, *ずうっとずっと大すきだよ*, *おてがみ*…). Hãy xác nhận đây là **lời kể lại riêng**, không chép lại bản văn/bản dịch gốc, và ghi nguồn tác phẩm trong `CREDITS.md`.
- Katakana chưa có phần dạy riêng **âm đục/bán đục** (`ガ`, `パ` chỉ xuất hiện lẻ tẻ) và **âm ghép** (`キャ` 0 lần).
- Chưa thấy dữ liệu **thứ tự nét** (không có `strokeOrder`/KanjiVG). Hàm chấm khớp nét (`evaluateCanvasGuideMatch`) là bước đầu tốt; thứ tự nét sẽ nâng giá trị luyện viết đáng kể (KanjiVG dùng giấy phép CC BY-SA, cần ghi nguồn).

### 4.5. Video & ghi âm trong Góc Phụ Huynh

- `living_media.js` (`saveVideo`, dòng ~1008): **không giới hạn dung lượng** file video cục bộ (IndexedDB), lỗi chỉ trả `false`. Thêm giới hạn (ví dụ 200 MB/video, tổng 1 GB), kiểm tra `navigator.storage.estimate()` và báo lỗi rõ ràng khi hết chỗ.
- `learning_plus.js:163-222`: ghi âm **không có giới hạn thời lượng**. Thêm tự dừng sau 10–15 giây.
- Nhúng YouTube (`youtube-nocookie.com`) mâu thuẫn nhẹ với dòng "không theo dõi người dùng" trong `CREDITS.md`, vì iframe vẫn tải tài nguyên của Google khi phát. Nên ghi chú rõ rằng chỉ **phụ huynh thêm link** mới có kết nối ngoài, và thêm `referrerpolicy="no-referrer"` cho iframe.

### 4.6. Nguồn ảnh

`CREDITS.md` ghi ảnh là "ảnh sưu tầm minh họa giáo dục và tranh vẽ SVG/watercolor". Với repo **công khai**, giấy phép MIT chỉ bảo vệ mã nguồn, không làm sạch quyền của ảnh người khác. Hãy lập bảng `ảnh → nguồn → giấy phép`, thay ảnh không rõ nguồn bằng ảnh CC0/CC-BY hoặc tranh vẽ riêng, hoặc chuyển repo sang **private** nếu chỉ dùng trong gia đình.

### 4.7. Hiệu năng & nhỏ lẻ

- **15 thẻ `<script>` đồng bộ** (`index.html:2160-2174`), không có `defer`. Thêm `defer` (giữ nguyên thứ tự) để trang hiện nhanh hơn trên máy yếu.
- HTML+CSS+JS ≈ **1,2 MB** (≈ 291 KB sau gzip); ảnh 8 MB; audio 78 MB. Chấp nhận được, nhưng `index.html` 135 KB và `style.css` 156 KB đang tăng nhanh.
- Import tiến độ **ghi đè ngay** (`app.js` ~dòng 3395–3430), không hỏi xác nhận và không giữ bản cũ. Nên tự tạo bản sao lưu tạm trước khi nhập.
- **Chưa có hồ sơ nhiều bé** và `localStorage` một khoá duy nhất.

---

## 5. 🟢 Gợi ý phát triển thêm

Xếp theo giá trị cho bé / công sức:

1. **Sửa lỗ hổng sao mastery (3.1) và chặt thưởng đua (4.1)** — nền để mọi hệ thống phần thưởng đáng tin. *Công sức thấp.*
2. **"Tải sẵn để học offline" + tách cache media (3.2)** — để iPad thật sự dùng được khi không có mạng. *Trung bình.*
3. **Rà soát 36 câu giải mã + thêm kiểm tra tự động vào audit (3.3)** — tính năng cốt lõi của chuỗi "đọc". *Trung bình (cần giáo viên/SGK đối chiếu).*
4. **Báo cáo tuần cho phụ huynh:** số ngày học, số từ lên mức ≥3, 5 từ/5 âm sai nhiều nhất (dữ liệu `wordStats` đã có đủ). Thêm vào Góc Phụ Huynh. *Trung bình.*
5. **Ghi âm giọng Ba/Mẹ cho từ khó và cặp thanh điệu** — `customVoiceStore` đã sẵn; thêm danh sách "nên ghi âm trước" dựa trên `wordStats` (từ bé hay sai). *Thấp–trung bình.*
6. **Cổng chữ thích ứng:** chọn cổng theo mức nhớ thấp (đã ưu tiên theo `wrong`; nên chuyển sang dùng `level` + quá hạn) và thêm cặp thanh điệu (ma/má/mà/mả/mã/mạ) cho bé quen tiếng Nhật. *Thấp.*
7. **Thứ tự nét cho Hiragana/Katakana/80 Kanji** với hoạt hình mẫu, giảm hỗ trợ dần. *Cao.*
8. **Hồ sơ nhiều bé** nếu có kế hoạch chia sẻ cho gia đình khác. *Trung bình.*
9. **Test hành vi tự động** (Playwright) cho: thưởng sao, Leitner, cổng chữ, đua, import/export. Bộ smoke test jsdom tôi dùng có thể làm điểm khởi đầu. *Trung bình.*

---

## 6. ✅ Đã kiểm tra, ổn

- **16/16 file JS** qua `node --check`; **528 khai báo toàn cục không trùng**; 623 ID không trùng; 0 hàm gọi trong HTML bị thiếu; 90 tài nguyên tham chiếu đều có.
- **Âm thanh:** 2.253 MP3 mỗi giọng, 0 lệch tên, 0 file hỏng (<800 B), **0 trùng giọng**, 477 key trong code đều có file; `tools/audit.py` báo **PASSED**.
- **Chạy trang (jsdom):** nạp trang không lỗi JS (chỉ lỗi mạng Google Fonts do môi trường kiểm thử); bấm qua 24 chế độ và hàng trăm nút không lỗi.
- **Bộ Leitner:** tăng/giảm mức và hẹn ngày đúng (đúng → +1 mức, hẹn 1/3/7/14 ngày; sai → −1 mức, ôn ngay hôm nay); `normalizePlusStateFields` giới hạn `level` về 0–4 và kiểm tra định dạng ngày khi nhập dữ liệu.
- **Bảo mật dữ liệu nhập:** `escHtml` dùng nhất quán cho tiêu đề video do phụ huynh nhập; ID YouTube bị giới hạn 11 ký tự + `encodeURIComponent`; import JSON kiểm tra kiểu, khoá bắt buộc và qua `migrateProgressData`.
- **Quyền riêng tư:** ghi âm chỉ bắt đầu sau khi bấm nút và lưu cục bộ (IndexedDB); không có kết nối ngoài ngoài Google Fonts và YouTube do phụ huynh thêm.
- **Toán (bản trước):** 21.000 phép tính sinh ngẫu nhiên, 0 sai đáp án (chưa chạy lại trên bản mới; thay đổi `math.js` là +210 dòng).
- **Tôn trọng trẻ nhỏ & trợ năng:** `prefers-reduced-motion` được xử lý trong hiệu ứng; 0 `<img>` thiếu `alt`; có cổng phụ huynh và Chế độ Tập Trung.

---

## 7. ➖ Chưa kiểm lại lần này

- Toán sinh đề ở bản mới (`math.js` thay đổi nhiều).
- 4 mini-game mới (`dino_dragon_games.js`) và Story Theater: mới kiểm nạp/bấm không lỗi, **chưa kiểm logic thắng/thua, thưởng sao, khớp phụ đề–hình** (commit cuối nói đã sửa lỗi lệch phụ đề, tôi chưa xác nhận).
- Hiển thị thật (bố cục, độ rõ ảnh sau khi đổi, 60fps trên iPad cũ).
- Chất lượng giọng sau khi tạo lại ~2.000 file bằng Edge Neural.

---

## 8. Thứ tự việc nên làm

| Thứ tự | Việc | Mục |
| :---: | :--- | :---: |
| 1 | Chặn thưởng mastery lặp lại | 3.1 |
| 2 | Ghi nhận đáp án cho quiz Hình/Giờ/Thứ | 3.4 |
| 3 | Tách cache media khỏi cache mã nguồn; xử lý `Range` | 3.2 |
| 4 | Rà soát 36 câu giải mã + thêm kiểm tra vào `tools/audit.py` | 3.3 |
| 5 | Làm cổng chữ ảnh hưởng đến Xu/hạng; đối thủ bám sát | 4.1 |
| 6 | Một hàm Fisher–Yates dùng chung | 4.2 |
| 7 | Giới hạn dung lượng video/ghi âm; ghi nguồn ảnh và truyện | 4.5, 4.6, 4.4 |
| 8 | `defer` cho script; xác nhận khi import | 4.7 |
| 9 | Báo cáo tuần, thứ tự nét, hồ sơ nhiều bé | 5 |

---

*Đánh giá dựa trên mã nguồn tại commit `4f3b9cd` và các phép đo trong môi trường giả lập; cần xác nhận lại trên thiết bị thật và với bé dùng thật.*
