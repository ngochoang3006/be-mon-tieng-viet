# 🦖 Tổng Hợp Hệ Thống Học Tập & Vui Chơi Lớp 1 Việt – Nhật Cho Bảo Long

> **Phiên bản:** Full-Year Grade 1 VN & JP + 20 Truyện Đọc 小1 chuẩn 80 Kanji MEXT + Các Nâng Cấp Tương Tác (`v20261129v22`)  
> **Cập nhật:** 29/11/2026 • **Git Branch:** `main`

---

## 1. Kiến Trúc & Các `class` / `function` Chính

Ứng dụng chạy hoàn toàn client-side (HTML5 + CSS3 + Vanilla JS + Canvas 2D + `2.452` cặp MP3 Edge Neural + IndexedDB ghi âm & video cục bộ + WebAudio + Service Worker PWA tách Shell/Media & `HTTP 206 Range`). Tổng cộng **15 module JS ứng dụng + `sw.js`** (`16` file `.js` ở gốc):

| File | Kích thước | Nhiệm vụ chính | Ghi chú kỹ thuật |
| :--- | :---: | :--- | :--- |
| [`data.js`](data.js) | 2.533 dòng<br>(133.773 B) | Dữ liệu Tiếng Việt, `36` câu Decodable Phonics chuẩn vần tích lũy (đã viết lại 14 câu vượt cấp), `12` nhóm cặp tối thiểu, Khủng long, Xe cộ, `6` Truyện VN | **1 top-level helper (`shuffleArray`)** |
| [`speech.js`](speech.js) | 774 dòng<br>(25.947 B) | Âm thanh 3 tầng Nam/Nữ Edge Neural, LRU `blobCache` (800 mục), `prefetchKeys`, `normalizeKey` NFC, iOS unlock & `DynamicsCompressorNode` | **`class SoundManager` (`46` methods)** |
| [`learning_plus.js`](learning_plus.js) | 1.540 dòng<br>(69.236 B) | Lộ trình hôm nay, Leitner SRS (cờ `masteryAwarded` + trần `30⭐/ngày`, ưu tiên từ yếu/trễ), Decodable `"🔊 Đọc cả câu"`, Góc Phụ Huynh (đa hồ sơ bé, precache offline pack, thu âm từ yếu) | **`30` functions + `customVoiceStore`** |
| [`story_scenes.js`](story_scenes.js) | 1.703 dòng<br>(80.908 B) | Hoạt họa 60fps cho toàn bộ **`20` truyện Nhật (`ja_story_1..20`) + `6` truyện Việt + `traffic_hero`**; `34` `BACKDROPS` & prop mới (Gấu, Rùa, Thủy cung, Jizo, Mặt trăng, Bướm, Bento, Sumo, Bồ công anh) | API: `window.storySceneRenderer` |
| [`living_media.js`](living_media.js) | 1.367 dòng<br>(58.819 B) | Rạp Phim Hoạt Hình 60fps (`26` truyện Việt–Nhật + Asagao + Giao thông), Kho Video Ba Mẹ (hạn mức `150MB/600MB` + `referrerpolicy="no-referrer"`), `livingFX` & `dinoBuddy` | API: `initLivingMedia`, `openStoryTheater`, `openVideoHub`, `customVideoStore` |
| [`dino_dragon_games.js`](dino_dragon_games.js) | 609 dòng<br>(25.646 B) | 4 Mini-Game Rồng & Khủng Long: Ấp Trứng Rồng (`8` màu), Rồng Bắt Chữ, Khủng Long Ăn Chữ (`EDIBLE_DINO_WORDS`), Ấp Trứng Khủng Long (`10` trứng) | API: `window.dinoDragonGames` |
| [`app.js`](app.js) | 3.562 dòng<br>(141.669 B) | Điều hướng, Tiến độ `localStorage`, Canvas 4 ô ly kèm Undo (`#btnCanvasUndo`), trần sao thành thạo ngày, tự sao lưu & xác nhận trước khi nhập JSON (`#parentImportConfirmRow`), 9 Mini-game | **`83` functions** |
| [`math.js`](math.js) | 1.932 dòng<br>(82.655 B) | Toán Lớp 1 VN & JP, Đồng hồ, Thước `cm` (`? cm` trong Quiz), 2D/3D, Thứ; tích hợp `recordAnswer` vào 10 câu đố Hình/Giờ/Thước/Thứ | **`28` functions** |
| [`science_life.js`](science_life.js) | 645 dòng<br>(36.400 B) | Tự nhiên & Đời sống, cây Bìm Bìm `あさがお`, 5 Giác quan & **Thí Nghiệm Vật Nổi – Vật Chìm** tương tác | **`9` functions** |
| [`ethics.js`](ethics.js) | 899 dòng<br>(45.236 B) | Đạo Đức Lớp 1 (`12` bài + `12` tình huống kèm `sit_*.svg` & `sc_topic_1.jpg`), Đèn giao thông & Phân loại rác | **`12` functions** |
| [`arts_pe.js`](arts_pe.js) | 918 dòng<br>(41.238 B) | Đàn Pianica **theo ánh sáng**, Pha màu, Vẽ tranh (**4 mẫu tô màu**, cỡ cọ, **cọ Cầu Vồng**) & **HLV Thể Dục 15s** | **`13` functions** |
| [`japanese.js`](japanese.js) | 4.581 dòng<br>(221.524 B) | Hiragana (`71`), Katakana (`46` + `25` Dakuon + `10` Yoon/Sokuon), `80` Kanji, **40 chữ hoạt họa nét mẫu MEXT (`playJaStrokeDemo`)** + Undo, **`20` Truyện Đọc 小1** chuẩn 100% 80 Kanji cấp 小1 | **`18` functions** |
| [`english.js`](english.js) | 696 dòng<br>(34.731 B) | Tiếng Anh Lớp 1 (`Jenny & Andrew`, `64` từ, Đố vui & Ghép từ) | **`10` functions** |
| [`dragons.js`](dragons.js) | 502 dòng<br>(23.507 B) | Vương Quốc Rồng (`8` loài), gầm rung + hạt nguyên tố, Đố vui, Lật thẻ, Ấp Trứng & Rồng Bắt Chữ | **`7` functions** |
| [`arcade.js`](arcade.js) | 1.521 dòng<br>(59.653 B) | Giải Đua 3 Chặng: AI bám đuổi thật, Cổng Chữ thưởng `+12 🪙` & Nitro `145`, stun sai cổng + phát lại đáp án, trần `120 🪙/ngày` | **`32` functions** |
| [`sw.js`](sw.js) | 144 dòng<br>(4.597 B) | Service Worker PWA (`baolong-shell-v20261129v22` + `baolong-media-v1`) kèm `HTTP 206 Partial Content` & precache 20 bìa SVG | **`1` helper (`handleMediaRangeRequest`)** |

---

## 2. Những Điểm Nâng Cấp Mới (`v20261129v22`)

1. **Mở Rộng Lên 20 Truyện Đọc Tiếng Nhật 小1 & Vá Lỗi Sách Học:** Sửa toàn bộ Kanji vượt cấp ở `ja_story_1..10` về đúng 80 Kanji MEXT 小1, sửa cốt truyện *Guồng Quay Tơ* Cảnh 6–8, *Củ Cải Khổng Lồ* L3/L6/L8, *Đám Mây Cá Voi* lớp `1-2`, *Momotaro* L1/L7, *So Sánh Xe* (`にもつ`), *Động Vật Sơ Sinh* L6 & huy hiệu *Ếch Và Cóc*; tạo thêm 10 bài đọc `ja_story_11..20` (`はなの みち`, `うらしまたろう`, `かさじぞう`, `おつきさま こんばんは`, `うみの かくれんぼ`, `あおむしと ちょうちょ`, `ぼくの おべんとう`, `ねずみの すもう`, `はやぶさ しんかんせん`, `たんぽぽの ちえ`) kèm SVG, hoạt họa đa cảnh và âm thanh Edge Neural Nam/Nữ.
2. **Hoàn Thiện Toàn Bộ Phản Hồi `FEEDBACK_BAN_CAP_NHAT.md`:** Vá khai thác sao Leitner, tách SW Shell/Media + HTTP 206 Range, chuẩn hóa 36 câu giải mã vần tích lũy, Fisher–Yates đồng loạt ở 50 chỗ tráo bài, `recordAnswer` cho Toán Hình/Giờ/Thước/Thứ, cân bằng AI & Xu Arcade, bảo vệ video YouTube/dung lượng & xác nhận nhập JSON.
3. **Nâng Cấp Trải Nghiệm Tương Tác:** Katakana Âm đục/Âm ghép, Hoạt họa 40 nét mẫu MEXT + Undo, Pianica Follow-the-Lights, Vẽ tranh theo mẫu tô màu + Cọ cầu vồng, HLV Thể dục 15s, Thí nghiệm Vật Nổi – Vật Chìm, Tải gói học Offline & Chuyển hồ sơ nhiều bé.

---

## 3. Kết Quả Kiểm Thử Sau Chỉnh Sửa Cuối (29/11/2026)

### A. Kiểm tra tĩnh tự động ([`tools/audit.py`](tools/audit.py))
```text
DOM IDs: html=633, dyn_js=95, getElementById=587, missing=0
Local Images: 81 referenced, missing=0
CSS Classes: used=778, defined=820, missing=0
A11y & Button types: checked 17 files, issues=0
Audio MP3s: female=2452, male=2452, size_mb=89.63, small=0, identical_FM=0, gtts_fff384c4=0
Puzzle checks: 229 lesson words + 12 hard cases verified
Decodable Phonics: 36 sentences verified strictly against cumulative rimes, errors=0
Fisher-Yates check: checked 16 JS files, biased_sorts=0
Audio Keys: checked=2452, missing=0, orphans=0
Node syntax check: skipped (node not installed)
Python JS structure check: 16 files checked
Const reassign check: checked 16 JS files, errors=0

AUDIT PASSED: All DOM, CSS, A11y, Image, Audio, Puzzle & JS checks clean!
```

### B. Kiểm thử trình duyệt Live (`http://127.0.0.1:8080/?v=20261129v22`)
- **Rà soát `v20` & Lật Thẻ:** Sửa lỗi `const` reassignment trong `initDinoMemoryGame` (`app.js`) & `initDragonMemoryGame` (`dragons.js`), lỗi `404` `vi_h_*`/`vi_k_*` ở `Đố Vui Nhật`, lỗi CSS nút mất `.active` nháy chữ trắng trên nền trắng (`style.css`), và đồng bộ live tên/sao hồ sơ bé ở top bar + Sticker Modal (`app.js`, `learning_plus.js`). Kiểm chứng sạch cả 9 mini-game, 5 chế độ Rồng & tất cả môn học (`0` console/pageerror, `0` HTTP >= 400).
- **Tab Giới Thiệu Web (`#aboutContainer`, `v22`):** Thêm tab `[data-mode="about"]` ở đầu Sidebar & `#btnOpenAboutTab` trên header, tối ưu `flex-wrap: wrap` cho mobile `390px` và xác nhận `0` console/pageerror, `0` HTTP `>= 400`.
- **Desktop `1280×800` & Mobile `390×844`:** `0` lỗi console, `0` pageerror, `0` HTTP `>= 400`; `46/46` thẻ Katakana, `25` Dakuon, `10` Yoon/Sokuon hiển thị đúng sau khi vá `item.kata`; đủ `20` Truyện đọc `小1` và `26` Phim Truyện Việt–Nhật trong Media Hub; Story Theater cảnh 6 *Guồng quay tơ* mùa tuyết & truyện mới `ja_story_11, 15, 19` chạy mượt; mobile `390×844` không tràn ngang. *(Do sandbox trình duyệt chặn `page.evaluate`, các hàm nội bộ được xác nhận qua tương tác UI và ảnh chụp thực tế).*

### C. Lịch sử Git gần nhất (`origin/main`)
```text
4f3b9cd fix: resolve image clarity, story caption mismatches, ruler quiz leak, and game logic bugs
02bcb7d feat: add multi-scene story animations, 4 dragon/dino mini-games, and fix mobile drawer
a702305 feat: add 60fps offline Story Theater, parent video library, living FX, and dino companion
af80334 feat: fix 100-point review issues, add subject illustrations, PWA support, and upgrade audit
8333273 feat: expand Japanese Grade 1 stories to 10 complete interactive tales with dual-voice Edge Neural audio
```
