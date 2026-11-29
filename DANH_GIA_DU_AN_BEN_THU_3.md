# 📋 Hồ Sơ Đánh Giá Dự Án Dành Cho Bên Thứ 3

> **Tên ứng dụng:** Bảo Long Thám Hiểm Tiếng Việt – Hệ Thống Học Tập & Vui Chơi Lớp 1 Song Ngữ Việt – Nhật  
> **Repository Git:** https://github.com/ngochoang3006/be-mon-tieng-viet.git  
> **Nhánh hiện tại:** `main` (nền `88593fe` + tái thiết kế toàn diện bố cục & công thái học `v20261130v26`)  
> **Ngày cập nhật hồ sơ & chạy kiểm thử:** 30/11/2026

Tài liệu này tổng hợp kiến trúc hàm, nội dung học tập, bản vá kiểm toán `FEEDBACK_BAN_CAP_NHAT.md`, hệ thống 20 Truyện Đọc Tiếng Nhật 小1 chuẩn 80 Kanji MEXT, **chuẩn chương trình Lớp 1 mới nhất 2026 Việt Nam (KNTT 2026–2027, QĐ 3588, TT 17/2025) & Nhật Bản (MEXT 令和6年度)**, nâng cấp Tiếng Việt (**12 Truyện Đọc Hiểu, 10 Luyện Câu & Dấu Câu, lọc 12 Nguyên âm/17 Phụ âm & tô Chữ Hoa 4 ô ly, Toán Điểm/Đoạn thẳng & Dài–Ngắn, 2 bài hát thiếu nhi VN trên Pianica**), kho **2.551 cặp MP3 song giọng Edge Neural** & kết quả kiểm thử thực tế.

---

## 1. Tóm Tắt Các `class` & `function` Trong Dự Án

Ứng dụng chạy hoàn toàn phía client (**HTML5 + CSS3 + Vanilla JavaScript + Canvas 2D + Service Worker PWA + IndexedDB**, không framework, không bundler, không backend). Tổng cộng có **15 module JS ứng dụng + `sw.js`** (`16` file `.js` ở gốc) gồm **1 class (`SoundManager` với `46` methods + WebAudio SFX)**, IIFE `storySceneRenderer` (`34` `BACKDROPS` & hoạt họa đa cảnh cho toàn bộ `20` truyện Nhật, `12` truyện Việt, `traffic_hero`), IIFE `dinoDragonGames` (`4` mini-game Rồng/Khủng Long) và IIFE `living_media.js`.

| File | Kích thước | Vai trò chính | Tổng `class` / `function` |
| :--- | :---: | :--- | :--- |
| [`data.js`](data.js) | 2.741 dòng<br>(144.086 B) | Kho dữ liệu Tiếng Việt KNTT 2026–2027: **12 Truyện Đọc Hiểu Lớp 1 (`st_vn1..12`)**, **10 bài Luyện Câu & Dấu Câu `. ? !` (`VN_SENTENCES_DATA`)**, 8 Quy tắc chính tả (`i/y`, Viết hoa), `DECODABLE_PHONICS_SENTENCES` (36 câu), 14 Đố Chính Tả | **1 top-level helper (`shuffleArray`)** |
| [`speech.js`](speech.js) | 774 dòng<br>(25.947 B) | Bộ điều phối âm thanh 3 tầng Nam/Nữ Edge Neural, mở khóa iOS an toàn, true LRU `blobCache` (800 mục), `prefetchKeys` giới hạn 4, `DynamicsCompressorNode`, ưu tiên ghi âm gia đình (IndexedDB) | **Class `SoundManager` (`46` methods)** |
| [`learning_plus.js`](learning_plus.js) | 1.545 dòng<br>(69.613 B) | Lộ trình hôm nay (**thu gọn mặc định 1 dòng + nút `#btnQuickReviewCompact`, đặt `#dueReviewInlineStage` độc lập ngoài `#dailyHubBody`**), Leitner SRS (`30⭐/ngày`), Decodable `"🔊 Đọc cả câu"`, Góc Phụ Huynh đa hồ sơ & precache | **30 top-level functions** + `customVoiceStore` |
| [`story_scenes.js`](story_scenes.js) | 1.773 dòng<br>(85.753 B) | **Bộ dựng cảnh hoạt họa 60fps (`STORYBOARDS` cho toàn bộ 20 truyện Nhật `ja_story_1..20` & 12 truyện Việt `st_vn1..12` + `traffic_hero`; `34` `BACKDROPS`, sprite mới: Chú chó Mực `dog`, Gấu, Rùa, Thủy cung, 6 Jizo, Bento, Sàn Sumo, Bồ công anh)** | **IIFE Module `window.storySceneRenderer` (`drawSceneAnimated`, `getSceneExtras`)** |
| [`living_media.js`](living_media.js) | 1.367 dòng<br>(58.862 B) | **Rạp Phim Hoạt Hình 60fps Offline (`storyTheater` cho 32 truyện Việt–Nhật + Asagao + Giao thông), Kho Video Ba Mẹ (`customVideoStore` giới hạn 150MB/tệp & 600MB tổng + kiểm tra `storage.estimate()` + `referrerpolicy="no-referrer"` trên `youtube-nocookie.com`), `livingFX` & `dinoBuddy`** | **IIFE Module (`initLivingMedia`, `openStoryTheater`, `openVideoHub`, `livingFX`, `dinoBuddy`, `customVideoStore`)** |
| [`dino_dragon_games.js`](dino_dragon_games.js) | 609 dòng<br>(25.646 B) | **4 Trò chơi Rồng & Khủng Long: Ấp Trứng Rồng (`8` màu trứng), Rồng Bắt Chữ, Cho Khủng Long Ăn Chữ (`EDIBLE_DINO_WORDS`) & Ấp Trứng Khủng Long Bí Ẩn (`10` trứng)** | **IIFE Module `window.dinoDragonGames`** |
| [`app.js`](app.js) | 3.833 dòng<br>(154.725 B) | Điều phối toàn app, **thanh chuyển cụm nhanh (`#quickHubBar`, `syncQuickLayoutState`), nút chuyển bài `◀/▶`, nút cuộn lên đầu `#btnScrollTop`**, lọc Nguyên/Phụ âm, 12 Bài Đọc Hiểu & 10 Luyện Câu, Canvas 4 ô ly tô Chữ Hoa & Undo | **87 top-level functions** |
| [`math.js`](math.js) | 2.339 dòng<br>(101.994 B) | Toán Lớp 1 KNTT 2026 & MEXT 小1: **Tính 3 số (`threeNums`)**, **Tab 6 Lời Văn & Vị Trí Không Gian (`なんばんめ`, 8 bài toán lời văn)**, Hình 2D/3D (thêm **Điểm & Đoạn thẳng**, **Dài hơn – Ngắn hơn**), Đồng hồ, Thước cm, `recordAnswer` | **35 top-level functions** |
| [`science_life.js`](science_life.js) | 669 dòng<br>(38.669 B) | **Tự nhiên & Xã hội** (đổi tên chuẩn KNTT 2026 & TT 17/2025) + `生活科`, **7 Chủ đề** (gồm Chủ đề 7 *Hoạt Động Trải Nghiệm & Quê Hương 2026*, `14` câu đố), trồng `あさがお`, 5 Giác quan & Thí nghiệm Nổi/Chìm | **9 top-level functions** |
| [`ethics.js`](ethics.js) | 923 dòng<br>(47.019 B) | Đạo Đức & HĐTN 2026 + `道徳`: **13 bài học** (bổ sung *Công dân số & quy tắc 20-20-20 bảo vệ mắt*), **13 tình huống**, **18 câu Nên/Không Nên**, Đèn giao thông & Phân loại rác | **12 top-level functions** |
| [`arts_pe.js`](arts_pe.js) | 930 dòng<br>(41.758 B) | Đàn Pianica 8 phím theo ánh sáng gồm **2 bài hát thiếu nhi VN (*Một Con Vịt*, *Cả Nhà Thương Nhau*)**, Pha màu, Vẽ tranh HiDPI (4 mẫu tô, cọ Cầu Vồng) & **HLV Thể Dục 15 giây** | **13 top-level functions** |
| [`japanese.js`](japanese.js) | 4.666 dòng<br>(226.315 B) | Tiếng Nhật 小1 (**MEXT 令和6年度 光村図書 2024–2027**): Hiragana (71), Katakana (46+25+10), 80 Kanji, 40 nét mẫu MEXT, **Kỹ năng Quốc ngữ 小1 (`は・を・へ`, `くちばし・つぼみ`, `ものの なまえ`)**, 20 Truyện Đọc 小1 | **19 top-level functions** |
| [`english.js`](english.js) | 696 dòng<br>(34.731 B) | Tiếng Anh Lớp 1 (`Jenny & Andrew`, 26 ABC, 8 chủ đề `64` từ, Đố vui & Ghép từ) | **10 top-level functions** |
| [`dragons.js`](dragons.js) | 502 dòng<br>(23.507 B) | Vương Quốc Rồng (`8` loài), gầm rung & hạt theo nguyên tố, Đố vui, Lật thẻ, Ấp Trứng & Rồng Bắt Chữ | **7 top-level functions** |
| [`arcade.js`](arcade.js) | 1.521 dòng<br>(59.653 B) | Giải Đua 3 Chặng: AI bám đuổi thực sự có sprint (`effectiveBase * 1.035`), Cổng Chữ thưởng `+12 🪙` sống + Nitro `145`, stun sai cổng + đọc lại đáp án, trần Xu Arcade `120 🪙/ngày` | **32 top-level functions** |
| [`sw.js`](sw.js) | 150 dòng<br>(4.822 B) | Service Worker PWA (`baolong-shell-v20261130v26` + `baolong-media-v1`): tách cache Shell và Media bền vững, hỗ trợ `HTTP 206 Partial Content` tua/phát âm thanh offline (`handleMediaRangeRequest`), precache đủ SVG truyện Nhật & 6 bìa SVG truyện Việt mới | **1 top-level helper (`handleMediaRangeRequest`)** |

---

## 2. Nâng Cấp Trọng Tâm Theo `FEEDBACK_BAN_CAP_NHAT.md` & Mở Rộng 20 Truyện Đọc 小1 (`v20261129v22`)

1. **Mở rộng & chuẩn hóa toàn bộ 20 Truyện Đọc Tiếng Nhật 小1 ([`japanese.js`](japanese.js), [`story_scenes.js`](story_scenes.js), [`tools/gen_ja_stories_audio.py`](tools/gen_ja_stories_audio.py)):**
   - **Sửa nội dung, chính tả & Kanji ở `ja_story_1..10`:** Sửa *Củ cải khổng lồ* (`あまくて おおきな`, bổ sung đủ dây chuyền kéo bà/ông/củ cải ở L6 & L8), *Đám mây cá voi* (đồng bộ lớp `1-2`, hạ `校庭`/`住` về Hiragana), *Guồng quay tơ* (chỉnh cốt truyện mùa đông tránh rét ở làng dưới chân núi – mùa xuân trở về thấy tơ quay dưới trăng đồng bộ với Cảnh 6 `winter_snow`), *Bức thư của Ếch và Cóc* (đổi huy hiệu `小1–小2`, đồng bộ câu kết L8), *Momotaro* (`bên bờ sông`, sửa động tác Chó cắn – Khỉ cào – Chim trĩ mổ ở L7), *So sánh các loại xe* (sửa lỗi chính tả `にもつ` thay cho `にもの`), *Động vật sơ sinh* (sửa kích thước Kangaroo sơ sinh `おやゆびの さきほど`), và **giản lược 100% Kanji vượt cấp ở cả 20 truyện về đúng danh sách 80 Kanji MEXT 小1** (`一..糸`).
   - **Bổ sung 10 truyện đọc 小1 mới (`ja_story_11..20`):** `はなの みち`, `うらしまたろう`, `かさじぞう`, `おつきさま こんばんは`, `うみの かくれんぼ`, `あおむしと ちょうちょ`, `ぼくの おべんとう`, `ねずみの すもう`, `はやぶさ しんかんせん`, `たんぽぽの ちえ` — mỗi truyện kèm ảnh bìa SVG `640×360`, 6 câu đọc (kana/romaji/dịch), 3 từ vựng, 2 câu đố 4 lựa chọn, 6 cảnh hoạt họa 60fps trong `STORYBOARDS` và âm thanh **Edge Neural Nam/Nữ** mới tổng hợp sạch.
2. **Xử lý triệt để toàn bộ hạng mục từ `FEEDBACK_BAN_CAP_NHAT.md`:**
   - Khóa khai thác sao thành thạo Leitner (`masteryAwarded` + trần `30⭐/ngày`) và ưu tiên ôn từ sai gần đây/quá hạn; thêm `"🔊 Đọc cả câu"` Decodable & viết lại 14 câu giải mã đúng thứ tự vần tích lũy; cập nhật toàn bộ 50 `.sort(() => Math.random() - 0.5)` sang **Fisher–Yates** `shuffleArray()`.
   - Tích hợp `recordAnswer` vào Toán Hình/Giờ/Thước/Thứ; cân bằng AI & thưởng Xu Giải Đua (`120 🪙/ngày`); tách cache PWA Shell/Media + `HTTP 206 Range`; hạn mức Video `150MB`/`600MB` + `referrerpolicy="no-referrer"`; xác nhận + tự sao lưu trước khi Import JSON; `<script defer>` trên 15 scripts; mở rộng [`CREDITS.md`](CREDITS.md).
3. **Tính năng tương tác mới cho bé & ba mẹ:** Katakana Âm đục (`ガ..ポ`) & Âm ghép (`キャ..チョ` & `ッ`), Hoạt họa Thứ tự nét chuẩn MEXT (40 chữ) + Undo bảng viết Việt/Nhật, Pianica theo ánh sáng, Bảng vẽ 4 mẫu tô màu + Cọ cầu vồng, HLV Thể dục 15 giây, Thí nghiệm Vật nổi – Vật chìm, Trình tải sẵn gói học Offline & Bộ chuyển hồ sơ nhiều bé.

---

## 3. Kho Âm Thanh & Học Liệu (`2.551` cặp MP3 = `5.102` tệp = `95,35 MB`)

- **100% Microsoft Edge Neural Voices** (`2.551` MP3 Nữ + `2.551` MP3 Nam = `95,35 MB`), gồm `421` khóa của `20` truyện Nhật `ja_story_1..20`, `36` câu Decodable Phonics tiếng Việt, **56 cặp âm thanh 2026** ([`tools/gen_2026_audio.py`](tools/gen_2026_audio.py)) và **43 cặp âm thanh nâng cấp Tiếng Việt Lớp 1** ([`tools/gen_vn_2026_audio.py`](tools/gen_vn_2026_audio.py): 6 truyện Việt mới `st_vn7..12`, 10 bài đặt câu `vi_sent_1..10`, Điểm & Đoạn thẳng / Dài–Ngắn, Nguyên âm đôi `ort_vowel_pair`).
- Kết quả kiểm toán: **`small = 0`**, **`identical_FM = 0`**, **`gtts_fff384c4 = 0`**, **`missing = 0`**, **`orphans = 0`**.

---

## 4. Log Kiểm Thử Sau Bản Cập Nhật Cuối (Ngày 29/11/2026)

### A. Kiểm tra tĩnh tự động ([`tools/audit.py`](tools/audit.py))
```text
DOM IDs: html=662, dyn_js=104, getElementById=621, missing=0
Local Images: 87 referenced, missing=0
CSS Classes: used=817, defined=866, missing=0
A11y & Button types: checked 17 files, issues=0
Audio MP3s: female=2551, male=2551, size_mb=95.35, small=0, identical_FM=0, gtts_fff384c4=0
Puzzle checks: 229 lesson words + 12 hard cases verified
Decodable Phonics: 36 sentences verified strictly against cumulative rimes, errors=0
Fisher-Yates check: checked 16 JS files, biased_sorts=0
Audio Keys: checked=2551, missing=0, orphans=0
Node syntax check: skipped (node not installed)
Python JS structure check: 16 files checked
Const reassign check: checked 16 JS files, errors=0

AUDIT PASSED: All DOM, CSS, A11y, Image, Audio, Puzzle & JS checks clean!
```

### B. Kiểm thử trình duyệt Live (`http://127.0.0.1:8080/?v=20261129v18`, `1280×800` & `390×844`)
- **Đợt QA 1 (`v17`):** Phát hiện 3 lỗi từ giao diện thực tế: 46 thẻ Katakana cơ bản bị hiện `undefined` (do `${item.label}`), nhắc sai phạm vi Yoon trong mô tả test và tiêu đề trang còn ghi `10 Truyện` thay vì `20 Truyện`. Toàn bộ đã được vá ngay trong [`japanese.js`](japanese.js) & [`index.html`](index.html). Ngoài ra `webview_browser` chặn `page.evaluate` trực tiếp nên kiểm tra runtime bằng tương tác UI + chụp màn hình trực quan.
- **Đợt QA 2 tái xác nhận (`v18`, `1280×800`):** `0` lỗi console, `0` pageerror, `0` lỗi HTTP `>= 400` qua 46 requests (`200 OK`); cả 46 thẻ Katakana (`ア..ン`), 25 Dakuon (`ガ..ポ`), 10 Yoon/Sokuon (`キャ..チョ` & `ッ`) hiển thị đúng ký tự; bấm thẻ `ア` tăng điểm Tiếng Nhật `0 → 2`; đủ `20` truyện đọc `小1` và `26` Phim Truyện Việt–Nhật; Story Theater dựng hoạt họa cảnh 6 *Guồng quay tơ* mùa tuyết & các truyện mới (`ja_story_11, 15, 19`); Vẽ nét mẫu MEXT, Undo bảng viết, Pianica, 4 mẫu tô màu, Vật Nổi–Chìm, Decodable `"🔊 Đọc cả câu"`, Toán 10 câu Hình/Giờ/Thước, Góc Phụ Huynh (`0/30⭐`, tải offline, đổi hồ sơ) & Mobile `390×844` không tràn ngang đều hoạt động chuẩn xác.

- **Đợt QA 3 tổng rà soát & sửa lỗi phát sinh (`v19` → `v20`):**
  - Sửa lỗi gán lại biến `const` sau chuyển đổi Fisher–Yates khiến hai game **Lật Thẻ Khủng Long** ([`app.js`](app.js) `pairDeck`) và **Lật Thẻ Rồng Thần** ([`dragons.js`](dragons.js) `deck`) không hiện thẻ; kiểm chứng lại cả 2 trò hiển thị đủ 12 thẻ (và 8/16 thẻ khi đổi độ khó) và lật/soi 2s chuẩn xác.
  - Sửa lỗi `404` trong `Đố Vui Nhật` ([`japanese.js`](japanese.js)) khi thẻ Hiragana/Katakana gọi nhầm `vi_h_*` / `vi_k_*` không tồn tại.
  - Sửa lỗi chữ trắng trên nền trắng ở các nút `.mode-pill` / `.game-tab-btn` / `.lesson-tab` vừa mất `.active` ([`style.css`](style.css)) do `transition: all 0.15s` tách nhịp giữa `background: linear-gradient` và `color`.
  - Đồng bộ live tên bé & số sao ở `#profileNameLabel` và `#stickerModalTitle` khi thêm/đổi hồ sơ nhiều bé; bổ sung `check_js_const_reassign()` vào [`tools/audit.py`](tools/audit.py).
  - Xác nhận trực tiếp trên `http://127.0.0.1:8080/?v=20261129v22`: **9/9 mini-game Game Hub**, **5/5 chế độ Rồng**, **Giải đua 3D/2D**, **Việt/Toán/Đạo Đức/Khoa Học/Nghệ Thuật/Anh/Nhật/Video/Phụ Huynh** chạy sạch `0` lỗi console, `0` pageerror, `0` HTTP `>= 400`.

- **Bổ sung Tab Giới Thiệu Web (`v21` → `v22`):** Thêm mục `[data-mode="about"]` (`ℹ️ Giới thiệu Web`) ở đầu Sidebar, nút `#btnOpenAboutTab` (`ℹ️ Giới thiệu`) trên thanh tiêu đề (đã sửa `flex-wrap: wrap` trên `.explorer-status-strip` để hiển thị gọn trên mobile `390×844`) và màn hình tổng quan `#aboutContainer` (6 thẻ tóm tắt tính năng bấm chuyển môn nhanh, hướng dẫn 3 bước cho người mới, cam kết an toàn/offline PWA), xác nhận `0` console/pageerror & `0` HTTP `>= 400` trên desktop & mobile.
- **Đồng bộ Chương trình Lớp 1 Mới Nhất 2026 VN & JP (`v23`):** Cập nhật Toán (`Tính 3 số MEXT`, `Tab 6 Lời Văn & Vị Trí Không Gian`), Tiếng Việt (Chính tả `i/y`, Viết hoa & Tư thế ngồi viết 3 ngón), Tự nhiên & Xã hội (đổi tên chuẩn & Chủ đề 7 Trải Nghiệm), Đạo đức (Công dân số 20-20-20) và Tiếng Nhật (`令和6年度 光村図書`: `は・を・へ`, `くちばし・つぼみ`, `ものの なまえ`), kèm `56` cặp MP3 Edge Neural mới (`2.508` cặp tổng). Xác nhận trực tiếp trên `http://127.0.0.1:8080/index.html?v=20261129v23` Desktop `1280×800` & Mobile `390×844`: `0` console errors, `0` pageerrors, `0` HTTP `>= 400` và không tràn ngang trên mobile.
- **Nâng cấp Chuyên Sâu Các Môn Tiếng Việt KNTT (`v24`):** Mở rộng **12 Bài Đọc Hiểu Tiếng Việt Lớp 1** (`st_vn7..12` kèm 6 SVG & hoạt họa 60fps `story_scenes.js` + sprite chó Mực), bổ sung **10 bài Luyện Câu & Dấu Câu `. ? !`** (`#vnSentencesContainer`), bộ lọc **12 Nguyên âm / 17 Phụ âm / 3 Nguyên âm đôi**, nút tô **Chữ Hoa (`Ba` / `A`)** 4 ô ly, Toán **Điểm & Đoạn thẳng** / **Dài–Ngắn**, 2 bài hát thiếu nhi VN (*Một Con Vịt*, *Cả Nhà Thương Nhau*), cùng `43` cặp MP3 mới (`2.551` cặp tổng). Kiểm chứng trên `?v=20261129v24` Desktop & Mobile `390×844` sạch `0` lỗi.
- **Nâng cấp Bố Cục & Công Thái Học Toàn Diện (`v25` → `v26`):** Thu gọn Sidebar để vừa khung laptop, gộp thanh chuyển cụm nhanh `#quickHubBar` + Breadcrumb `#activeBreadcrumbTitle`, mặc định thu gọn `#dailyHubHost` thành 1 thanh mỏng có `#btnQuickReviewCompact`, sửa `.lesson-tabs-track` sang `flex-wrap` trên Desktop & lưới 4 cột trên Mobile (hết cắt nửa chữ `Bài 2 / Bài 10`), tích hợp `◀/▶` chuyển bài & `#btnScrollTop`, cùng thu gọn `#dinoBuddyDock` chống đè chữ thẻ. Bản `v25` đã qua kiểm chứng Chromium live (`1280×720` & `390×844`: `0` console/pageerrors, `0` HTTP `>= 400`, trọn hàng thẻ đầu trên viewport); 5 tinh chỉnh cuối trong `v26` (Sidebar 15/15 vừa `y <= 720`, `#quickHubBar` 1 dòng, tắt transition nháy nền trắng, ẩn hộp bubble `.dino-buddy-bubble:not(.show)`, `visibility: hidden` cho `#btnScrollTop`) đã qua [`tools/audit.py`](tools/audit.py) sạch lỗi (bỏ qua tái kiểm tra Chromium `v26` theo xác nhận người dùng do subagent `flash` hết quota 429).

---

## 5. Việc Còn Lại & Điểm Mở

1. **Kiểm tra trên thiết bị iOS thật & `node --check`:** `Node.js` chưa cài trên máy kiểm thử nên bước `node --check` trong `audit.py` được bỏ qua; khuyến nghị kiểm tra thêm phát audio/video cục bộ và Service Worker `HTTP 206 Range` trực tiếp trên Safari iPhone/iPad.
