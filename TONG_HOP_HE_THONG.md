# 🦖 Tổng Hợp Hệ Thống Học Tập & Vui Chơi Lớp 1 Việt – Nhật Cho Bảo Long

> **Phiên bản:** Chuẩn 2026 VN KNTT 2026–2027 & JP MEXT 令和6年度 + Nâng Cấp Tiếng Việt & Bố Cục Toàn Diện (`v20261130v26`)  
> **Cập nhật:** 30/11/2026 • **Git Branch:** `main`

---

## 1. Kiến Trúc & Các `class` / `function` Chính

Ứng dụng chạy hoàn toàn client-side (HTML5 + CSS3 + Vanilla JS + Canvas 2D + `2.551` cặp MP3 Edge Neural + IndexedDB ghi âm & video cục bộ + WebAudio + Service Worker PWA tách Shell/Media & `HTTP 206 Range`). Tổng cộng **15 module JS ứng dụng + `sw.js`** (`16` file `.js` ở gốc):

| File | Kích thước | Nhiệm vụ chính | Ghi chú kỹ thuật |
| :--- | :---: | :--- | :--- |
| [`data.js`](data.js) | 2.741 dòng<br>(144.086 B) | Dữ liệu Tiếng Việt KNTT 2026–2027: **`12` Truyện Đọc (`st_vn1..12`)**, **`10` bài Luyện Câu & Dấu Câu `. ? !`**, `8` chính tả & `14` đố, `36` Decodable, `12` cặp tối thiểu | **1 top-level helper (`shuffleArray`)** |
| [`speech.js`](speech.js) | 774 dòng<br>(25.947 B) | Âm thanh 3 tầng Nam/Nữ Edge Neural, LRU `blobCache` (800 mục), `prefetchKeys`, `normalizeKey` NFC, iOS unlock & `DynamicsCompressorNode` | **`class SoundManager` (`46` methods)** |
| [`learning_plus.js`](learning_plus.js) | 1.545 dòng<br>(69.613 B) | Lộ trình hôm nay (**thu gọn mặc định 1 dòng + `#btnQuickReviewCompact`**, `#dueReviewInlineStage` đặt ngoài `#dailyHubBody`), Leitner SRS, Decodable, Góc Phụ Huynh đa hồ sơ | **`30` functions + `customVoiceStore`** |
| [`story_scenes.js`](story_scenes.js) | 1.773 dòng<br>(85.753 B) | Hoạt họa 60fps cho toàn bộ **`20` truyện Nhật (`ja_story_1..20`) + `12` truyện Việt (`st_vn1..12`) + `traffic_hero`**; `34` `BACKDROPS`, thêm sprite Chú chó Mực `dog` | API: `window.storySceneRenderer` |
| [`living_media.js`](living_media.js) | 1.367 dòng<br>(58.862 B) | Rạp Phim Hoạt Hình 60fps (**`32` truyện Việt–Nhật** + Asagao + Giao thông), Kho Video Ba Mẹ (hạn mức `150MB/600MB` + `referrerpolicy="no-referrer"`), `livingFX` & `dinoBuddy` | API: `initLivingMedia`, `openStoryTheater`, `openVideoHub`, `customVideoStore` |
| [`dino_dragon_games.js`](dino_dragon_games.js) | 609 dòng<br>(25.646 B) | 4 Mini-Game Rồng & Khủng Long: Ấp Trứng Rồng (`8` màu), Rồng Bắt Chữ, Khủng Long Ăn Chữ (`EDIBLE_DINO_WORDS`), Ấp Trứng Khủng Long (`10` trứng) | API: `window.dinoDragonGames` |
| [`app.js`](app.js) | 3.833 dòng<br>(154.725 B) | Điều hướng, **Quick Hub Bar + Breadcrumb + `◀/▶` chuyển bài + `#btnScrollTop`**, Lọc Nguyên/Phụ âm, 12 Truyện & 10 Luyện Câu, Tô Chữ Hoa + Undo | **`87` functions** |
| [`math.js`](math.js) | 2.339 dòng<br>(101.994 B) | Toán Lớp 1 KNTT 2026 & MEXT 小1: **Tính 3 số (`threeNums`)**, **Tab 6 Lời Văn & Vị Trí (`なんばんめ`, 8 bài lời văn)**, thêm **Điểm & Đoạn thẳng**, **Dài hơn–Ngắn hơn**, Đồng hồ, Thước `cm` | **`35` functions** |
| [`science_life.js`](science_life.js) | 669 dòng<br>(38.669 B) | **Tự nhiên & Xã hội** (KNTT 2026 & TT 17/2025) + `生活科`: **7 Chủ đề** (gồm Trải Nghiệm 2026, `14` câu đố), trồng `あさがお`, 5 Giác quan & Nổi/Chìm | **`9` functions** |
| [`ethics.js`](ethics.js) | 923 dòng<br>(47.019 B) | Đạo Đức & HĐTN 2026 (`13` bài + `13` tình huống + `18` câu Nên/Không Nên, gồm *Công dân số 20-20-20*), Đèn GT & Rác | **`12` functions** |
| [`arts_pe.js`](arts_pe.js) | 930 dòng<br>(41.758 B) | Đàn Pianica theo ánh sáng (**gồm 2 bài thiếu nhi VN: *Một Con Vịt*, *Cả Nhà Thương Nhau***), Pha màu, Vẽ tranh & HLV Thể Dục 15s | **`13` functions** |
| [`japanese.js`](japanese.js) | 4.666 dòng<br>(226.315 B) | Hiragana (`71`), Katakana (`46+25+10`), `80` Kanji, 40 nét mẫu MEXT, **Kỹ năng `令和6年度 光村図書` (`は・を・へ`, `くちばし・つぼみ`, `ものの なまえ`)**, **`20` Truyện Đọc 小1** | **`19` functions** |
| [`english.js`](english.js) | 696 dòng<br>(34.731 B) | Tiếng Anh Lớp 1 (`Jenny & Andrew`, `64` từ, Đố vui & Ghép từ) | **`10` functions** |
| [`dragons.js`](dragons.js) | 502 dòng<br>(23.507 B) | Vương Quốc Rồng (`8` loài), gầm rung + hạt nguyên tố, Đố vui, Lật thẻ, Ấp Trứng & Rồng Bắt Chữ | **`7` functions** |
| [`arcade.js`](arcade.js) | 1.521 dòng<br>(59.653 B) | Giải Đua 3 Chặng: AI bám đuổi thật, Cổng Chữ thưởng `+12 🪙` & Nitro `145`, stun sai cổng + phát lại đáp án, trần `120 🪙/ngày` | **`32` functions** |
| [`sw.js`](sw.js) | 150 dòng<br>(4.822 B) | Service Worker PWA (`baolong-shell-v20261130v26` + `baolong-media-v1`) kèm `HTTP 206 Partial Content` & precache bìa SVG Nhật/Việt | **`1` helper (`handleMediaRangeRequest`)** |

---

## 2. Những Điểm Nâng Cấp Mới (`v20261130v26`)

1. **Mở Rộng Lên 20 Truyện Đọc Tiếng Nhật 小1 & Vá Lỗi Sách Học:** Sửa toàn bộ Kanji vượt cấp ở `ja_story_1..10` về đúng 80 Kanji MEXT 小1, sửa cốt truyện *Guồng Quay Tơ* Cảnh 6–8, *Củ Cải Khổng Lồ* L3/L6/L8, *Đám Mây Cá Voi* lớp `1-2`, *Momotaro* L1/L7, *So Sánh Xe* (`にもつ`), *Động Vật Sơ Sinh* L6 & huy hiệu *Ếch Và Cóc*; tạo thêm 10 bài đọc `ja_story_11..20` (`はなの みち`, `うらしまたろう`, `かさじぞう`, `おつきさま こんばんは`, `うみの かくれんぼ`, `あおむしと ちょうちょ`, `ぼくの おべんとう`, `ねずみの すもう`, `はやぶさ しんかんせん`, `たんぽぽの ちえ`) kèm SVG, hoạt họa đa cảnh và âm thanh Edge Neural Nam/Nữ.
2. **Hoàn Thiện Toàn Bộ Phản Hồi `FEEDBACK_BAN_CAP_NHAT.md`:** Vá khai thác sao Leitner, tách SW Shell/Media + HTTP 206 Range, chuẩn hóa 36 câu giải mã vần tích lũy, Fisher–Yates đồng loạt ở 50 chỗ tráo bài, `recordAnswer` cho Toán Hình/Giờ/Thước/Thứ, cân bằng AI & Xu Arcade, bảo vệ video YouTube/dung lượng & xác nhận nhập JSON.
3. **Nâng Cấp Trải Nghiệm Tương Tác:** Katakana Âm đục/Âm ghép, Hoạt họa 40 nét mẫu MEXT + Undo, Pianica Follow-the-Lights, Vẽ tranh theo mẫu tô màu + Cọ cầu vồng, HLV Thể dục 15s, Thí nghiệm Vật Nổi – Vật Chìm, Tải gói học Offline & Chuyển hồ sơ nhiều bé.
4. **Đồng Bộ Chương Trình Lớp 1 Mới Nhất 2026 (`v20261129v23`):** Cập nhật Toán **Tính 3 số (`threeNums`)**, Tab **Lời Văn & Vị Trí Không Gian (`なんばんめ`, 8 bài toán lời văn KNTT/MEXT)**; Tiếng Việt Chính tả `i/y` + Viết hoa + Tư thế ngồi viết 3 ngón BGD&ĐT; **Tự nhiên & Xã hội** (đổi tên chuẩn, thêm Chủ đề 7 Trải Nghiệm & câu đố `sc_q13..14`); Đạo đức *Công dân số 20-20-20*; Tiếng Nhật `令和6年度 光村図書` (`は・を・へ`, `くちばし・つぼみ`, `ものの なまえ`) cùng `56` cặp MP3 Edge Neural mới (`2.508` cặp).
5. **Nâng Cấp Chuyên Sâu Các Môn Tiếng Việt (`v20261129v24`):** Mở rộng lên **12 Bài Đọc Hiểu Lớp 1** (`st_vn7..12` + 6 SVG + hoạt họa 60fps & sprite chó Mực), **10 bài Luyện Câu & Dấu Câu `. ? !`**, lọc **12 Nguyên âm / 17 Phụ âm / 3 Nguyên âm đôi**, tập tô **Chữ Hoa (`Ba`/`A`)** 4 ô ly, Toán **Điểm & Đoạn thẳng / Dài–Ngắn**, **2 bài hát thiếu nhi VN** trên Pianica (*Một Con Vịt*, *Cả Nhà Thương Nhau*) cùng `43` cặp MP3 mới (`2.551` cặp tổng).
6. **Tái Thiết Kế Bố Cục & Công Thái Học (`v20261130v25` → `v20261130v26`):** Sidebar 15/15 môn gọn vừa chiều cao laptop, thanh chuyển cụm nhanh `#quickHubBar` 1 hàng + `#activeBreadcrumbTitle`, Lộ trình hôm nay thu gọn mặc định 1 dòng có `#btnQuickReviewCompact`, danh sách 12 bài xếp tự xuống dòng trên Desktop & lưới 4 cột trên Mobile (không cắt nửa chữ), tích hợp `◀/▶` chuyển bài + `#btnScrollTop`, thu gọn `#dinoBuddyDock` & ẩn khung bubble khi im lặng tránh đè chữ.

---

## 3. Kết Quả Kiểm Thử Sau Chỉnh Sửa Cuối (30/11/2026)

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

### B. Kiểm thử trình duyệt Live (`http://127.0.0.1:8080/?v=20261129v22`)
- **Rà soát `v20` & Lật Thẻ:** Sửa lỗi `const` reassignment trong `initDinoMemoryGame` (`app.js`) & `initDragonMemoryGame` (`dragons.js`), lỗi `404` `vi_h_*`/`vi_k_*` ở `Đố Vui Nhật`, lỗi CSS nút mất `.active` nháy chữ trắng trên nền trắng (`style.css`), và đồng bộ live tên/sao hồ sơ bé ở top bar + Sticker Modal (`app.js`, `learning_plus.js`). Kiểm chứng sạch cả 9 mini-game, 5 chế độ Rồng & tất cả môn học (`0` console/pageerror, `0` HTTP >= 400).
- **Tab Giới Thiệu Web (`#aboutContainer`, `v22`), Chương trình 2026 (`v23`) & Chuyên sâu Tiếng Việt (`v24`):** Xác nhận trực tiếp trên Desktop `1280×800` & Mobile `390×844` (`0` console errors, `0` pageerrors, `0` HTTP `>= 400`, `0` lỗi tràn ngang); `?v=20261129v24` xác nhận 12 truyện Việt + Rạp Phim cảnh chó Mực, 10 Luyện Câu, lọc Nguyên/Phụ âm, tô Chữ Hoa `"Ba"`, nút loa đáp án không đè chữ và 2 bài hát VN.
- **Bố Cục Mới (`v25` → `v26`):** `v25` đã qua kiểm chứng Chromium live trên Desktop `1280×720` & Mobile `390×844` (`0` console/pageerrors, `0` HTTP `>= 400`, lộ trọn hàng thẻ đầu tiên và không cắt chữ); 5 tinh chỉnh cuối ở `v26` đã qua [`tools/audit.py`](tools/audit.py) sạch lỗi (bỏ qua tái kiểm tra Chromium `v26` theo xác nhận người dùng do subagent `flash` hết quota 429).
- **Desktop `1280×800` & Mobile `390×844`:** `0` lỗi console, `0` pageerror, `0` HTTP `>= 400`; `46/46` thẻ Katakana, `25` Dakuon, `10` Yoon/Sokuon hiển thị đúng sau khi vá `item.kata`; đủ `20` Truyện đọc `小1` và `26` Phim Truyện Việt–Nhật trong Media Hub; Story Theater cảnh 6 *Guồng quay tơ* mùa tuyết & truyện mới `ja_story_11, 15, 19` chạy mượt; mobile `390×844` không tràn ngang. *(Do sandbox trình duyệt chặn `page.evaluate`, các hàm nội bộ được xác nhận qua tương tác UI và ảnh chụp thực tế).*

### C. Lịch sử Git gần nhất (`origin/main`)
```text
88593fe feat: expand VN Grade 1 reading stories, sentence quiz, vowel filter, uppercase writing, and music/math (v20261129v24)
a054d09 feat: align Grade 1 content with 2026 VN KNTT and JP MEXT Reiwa 6 curricula (v20261129v23)
9d6874d feat: add interactive About tab and responsive header pill for first-time visitors (v20261129v22)
94afb0d fix: resolve memory flip-card const crash, JA quiz 404s, tab white-text flash, and profile HUD sync (v20261129v20)
5f57a7c feat: fix feedback issues, standardize Grade 1 Japanese stories, and add 10 new illustrated tales (v20261129v18)
4f3b9cd fix: resolve image clarity, story caption mismatches, ruler quiz leak, and game logic bugs
02bcb7d feat: add multi-scene story animations, 4 dragon/dino mini-games, and fix mobile drawer
a702305 feat: add 60fps offline Story Theater, parent video library, living FX, and dino companion
af80334 feat: fix 100-point review issues, add subject illustrations, PWA support, and upgrade audit
8333273 feat: expand Japanese Grade 1 stories to 10 complete interactive tales with dual-voice Edge Neural audio
```
