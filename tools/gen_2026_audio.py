import asyncio
import hashlib
import os
import pathlib
import sys
import aiohttp
import edge_tts

ROOT = pathlib.Path(r"c:\Users\Admin\Documents\AIcode\MonhoctiengViet")
FEMALE_DIR = ROOT / "audio" / "female"
MALE_DIR = ROOT / "audio" / "male"

ITEMS = [
    # Vietnamese 2026 Orthography & Posture
    {
        "key": "ort_iy",
        "text": "Phân biệt I ngắn và Y dài. Sau phụ âm thường viết I ngắn như bi, chị, nghỉ. Viết Y dài ở đầu tiếng không có phụ âm như y tá, yêu quý hoặc sau âm đệm U như quyển, tuyết.",
        "lang": "vi",
    },
    {
        "key": "ort_hoa",
        "text": "Quy tắc viết hoa lớp 1. Luôn viết hoa chữ cái đầu câu sau dấu chấm và viết hoa tất cả các tiếng trong tên riêng người và địa danh như Nguyễn Bảo Long, Hà Nội, Việt Nam, Nhật Bản.",
        "lang": "vi",
    },
    {
        "key": "ort_posture",
        "text": "Tư thế ngồi viết chuẩn. Ngồi thẳng lưng, không tì ngực vào bàn, mắt cách vở 25 đến 30 xăng ti mét, cầm bút bằng 3 ngón tay và viết hoa đầu câu cùng tên riêng.",
        "lang": "vi",
    },
    {"key": "oq_q_oq13", "text": "Từ y tá, chọn chữ nào đúng?", "lang": "vi"},
    {"key": "oq_q_oq14", "text": "Từ viên bi, chọn chữ nào đúng?", "lang": "vi"},
    {"key": "oq_letter_i", "text": "chữ i ngắn", "lang": "vi"},
    {"key": "oq_letter_y", "text": "chữ y dài", "lang": "vi"},

    # Math 2026 Spatial Positions & Word Problems
    {"key": "math_pos_1", "text": "Ở trên. Nằm phía cao hơn vật khác, ví dụ ngôi sao ở trên cùng trên kệ.", "lang": "vi"},
    {"key": "math_pos_2", "text": "Ở dưới. Nằm phía thấp hơn vật khác, ví dụ tàu đồ chơi ở dưới gấu bông.", "lang": "vi"},
    {"key": "math_pos_3", "text": "Bên trái. Nằm về phía tay trái của bé, đầu đoàn tàu đang hướng sang trái.", "lang": "vi"},
    {"key": "math_pos_4", "text": "Bên phải. Nằm về phía tay phải của bé, quả táo ở toa cuối cùng bên phải.", "lang": "vi"},
    {"key": "math_pos_5", "text": "Ở giữa. Nằm ở chính giữa hai bạn hai bên, gấu bông ở giữa sao và tàu.", "lang": "vi"},
    {"key": "math_pos_6", "text": "Thứ tự. Đếm từ trái sang phải: thứ 1, thứ 2, thứ 3, khác với đếm tổng cộng tất cả.", "lang": "vi"},
    {"key": "math_pos_q1", "text": "Từ trái sang phải, chạm vào bạn đứng thứ 3!", "lang": "vi"},
    {"key": "math_pos_q2", "text": "Chạm vào bạn đứng đầu tiên bên trái đoàn tàu!", "lang": "vi"},
    {"key": "math_pos_q3", "text": "Chạm vào món đồ nằm ở trên cùng trên kệ đồ chơi!", "lang": "vi"},
    {"key": "math_pos_q4", "text": "Chạm vào món đồ nằm ở giữa trên kệ đồ chơi!", "lang": "vi"},
    {"key": "math_pos_q5", "text": "Chạm vào món đồ nằm ở dưới cùng trên kệ đồ chơi!", "lang": "vi"},
    {"key": "math_pos_q6", "text": "Từ trái sang phải, chạm vào món ở toa thứ 5 bên phải nhất!", "lang": "vi"},
    {"key": "math_wp_1", "text": "Trên cành cây có 5 chú chim. Bay tới thêm 3 chú chim nữa. Hỏi trên cành cây có tất cả mấy chú chim?", "lang": "vi"},
    {"key": "math_wp_2", "text": "Bảo Long có 9 cái kẹo. Con chia cho em 4 cái kẹo. Hỏi Bảo Long còn lại mấy cái kẹo?", "lang": "vi"},
    {"key": "math_wp_3", "text": "Xếp hàng lên tàu Shinkansen, phía trước Bảo Long có 3 bạn nhỏ. Hỏi Bảo Long đứng ở vị trí thứ mấy?", "lang": "vi"},
    {"key": "math_wp_4", "text": "Hộp trái có 8 mô hình khủng long. Hộp phải có 5 mô hình khủng long. Cả hai hộp có tất cả bao nhiêu mô hình?", "lang": "vi"},
    {"key": "math_wp_5", "text": "Cửa hàng có 14 quả bóng bay. Buổi sáng đã bán đi 6 quả. Hỏi cửa hàng còn lại bao nhiêu quả bóng bay?", "lang": "vi"},
    {"key": "math_wp_6", "text": "Lớp 1A trồng được 20 cây hoa, lớp 1B trồng được 30 cây hoa. Cả hai lớp trồng được tất cả bao nhiêu cây hoa?", "lang": "vi"},
    {"key": "math_wp_7", "text": "Trên xe buýt đang có 7 hành khách. Tới trạm đầu lên thêm 3 người, sau đó xuống 2 người. Trên xe bây giờ có mấy người?", "lang": "vi"},
    {"key": "math_wp_8", "text": "Trong giỏ có 12 quả dâu tây đỏ và 6 quả dâu tây trắng. Trong giỏ có tất cả bao nhiêu quả dâu tây?", "lang": "vi"},

    # Science 2026 Topic 7 & Quiz
    {"key": "sc_card_25", "text": "Sắp xếp góc học tập. Bàn học gọn gàng, đèn đặt bên trái tránh sấp bóng và xếp sách vở ngăn nắp theo môn.", "lang": "vi"},
    {"key": "sc_card_26", "text": "Ứng phó mưa bão, nắng nóng. Mưa giông sấm sét không trú dưới cây to, nắng gắt đội mũ và uống nước đầy đủ.", "lang": "vi"},
    {"key": "sc_card_27", "text": "Quê hương và địa phương mới. Yêu quý quê hương, giữ khu phố xanh sạch đẹp.", "lang": "vi"},
    {"key": "sc_card_28", "text": "Trò chơi dân gian Việt Nhật. Khám phá kéo co, ô ăn quan Việt Nam và Kendama, Koma quay trong môn Seikatsuka Nhật.", "lang": "vi"},
    {"key": "sc_q13", "text": "Trong góc học tập Lớp 1, khi bé viết bằng tay phải thì nên đặt đèn bàn ở bên nào?", "lang": "vi"},
    {"key": "sc_opt_lamp_left", "text": "Bên tay trái để khỏi sấp bóng", "lang": "vi"},
    {"key": "sc_opt_lamp_under", "text": "Đặt dưới gầm bàn tối om", "lang": "vi"},
    {"key": "sc_opt_lamp_back", "text": "Đặt sau lưng che ánh sáng", "lang": "vi"},
    {"key": "sc_opt_lamp_off", "text": "Tắt đèn đọc trong bóng tối", "lang": "vi"},
    {"key": "sc_q14", "text": "Hoạt động nào là trò chơi dân gian bổ ích trong Hoạt động trải nghiệm Việt Nhật?", "lang": "vi"},
    {"key": "sc_opt_folk_game", "text": "Ô ăn quan và Kendama", "lang": "vi"},
    {"key": "sc_opt_play_outlet", "text": "Chọc que vào ổ điện", "lang": "vi"},
    {"key": "sc_opt_push_stair", "text": "Xô đẩy trên cầu thang", "lang": "vi"},
    {"key": "sc_opt_litter_yard", "text": "Vứt rác ra sân trường", "lang": "vi"},

    # Ethics 2026 Digital Citizenship & 20-20-20
    {"key": "ethics_lesson_13", "text": "An toàn trên mạng và quy tắc 20 20 20 bảo vệ mắt. Chỉ xem màn hình khi ba mẹ cho phép, không bấm vào quảng cáo lạ và nhìn xa 20 giây sau mỗi 20 phút.", "lang": "vi"},
    {"key": "ethics_sit_13", "text": "Đang học trên máy tính bảng thì hiện ra bảng lạ bảo bấm vào để nhận quà miễn phí. Bảo Long làm gì?", "lang": "vi"},
    {"key": "ethics_sit13_good", "text": "Không tự bấm vào bảng lạ mà gọi ba mẹ kiểm tra giúp ngay", "lang": "vi"},
    {"key": "ethics_sit13_bad", "text": "Tò mò bấm ngay vào nút nhận quà nhấp nháy", "lang": "vi"},
    {"key": "ethics_tf_17", "text": "Thực hành quy tắc 20 20 20: xem màn hình 20 phút thì nghỉ nhìn xa bảo vệ mắt", "lang": "vi"},
    {"key": "ethics_tf_18", "text": "Tự ý bấm vào quảng cáo lạ hoặc nhắn tin cho người chưa quen trên mạng", "lang": "vi"},

    # Japanese FY2026 Reiwa 6 Mitsumura Kokugo
    {"key": "ja_mext_1", "text": "ぼくは いちねんせいです。", "lang": "ja"},
    {"key": "ja_mext_2", "text": "ほんを よみます。", "lang": "ja"},
    {"key": "ja_mext_3", "text": "がっこうへ いきます。", "lang": "ja"},
    {"key": "ja_mext_4", "text": "これは なんでしょう。きつつきの くちばしです。", "lang": "ja"},
    {"key": "ja_mext_5", "text": "きつつきは かたい きに あなを あけます。", "lang": "ja"},
    {"key": "ja_mext_6", "text": "あさがおの つぼみは くるくる まいて います。", "lang": "ja"},
    {"key": "ja_mext_7", "text": "りんご、みかん、いちごは くだものです。", "lang": "ja"},
    {"key": "ja_mext_8", "text": "たい、まぐろ、さけは さかなです。", "lang": "ja"},
    {"key": "ja_mext_9", "text": "えんぴつ、けしごむ、のーとは ぶんぼうぐです。", "lang": "ja"},
]


def sha256_file(path: pathlib.Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def clean_vi_tts(text: str) -> str:
    s = text.replace("→", ", ").replace("—", ", ").replace("-", " ")
    s = " ".join(s.split()).strip()
    if s and not s.endswith((".", "!", "?")):
        s += "."
    return s


async def try_one(job, sem):
    path, text, voice, rate, _allow_period_swap = job
    tmp = path.with_suffix(".mp3.tmp")
    async with sem:
        try:
            conn = aiohttp.TCPConnector(resolver=aiohttp.ThreadedResolver())
            await edge_tts.Communicate(
                text, voice, rate=rate, connector=conn, connect_timeout=10, receive_timeout=15
            ).save(str(tmp))
            if tmp.stat().st_size < 500:
                return job, False
            os.replace(tmp, path)
            return job, True
        except Exception:
            if tmp.exists():
                tmp.unlink()
            return job, False


async def main():
    print(f"edge_tts version: {getattr(edge_tts, '__version__', 'unknown')}", flush=True)
    FEMALE_DIR.mkdir(parents=True, exist_ok=True)
    MALE_DIR.mkdir(parents=True, exist_ok=True)
    force = "--force" in sys.argv

    jobs = []
    for it in ITEMS:
        key = it["key"]
        lang = it["lang"]
        text = it["text"] if lang == "ja" else clean_vi_tts(it["text"])
        if lang == "ja":
            f_voice, f_rate = "ja-JP-NanamiNeural", "+0%"
            m_voice, m_rate = "ja-JP-KeitaNeural", "+0%"
        else:
            f_voice, f_rate = "vi-VN-HoaiMyNeural", "-6%"
            m_voice, m_rate = "vi-VN-NamMinhNeural", "+0%"

        fpath = FEMALE_DIR / f"{key}.mp3"
        mpath = MALE_DIR / f"{key}.mp3"
        if force or not (fpath.exists() and fpath.stat().st_size >= 500):
            jobs.append([fpath, text, f_voice, f_rate, lang == "vi"])
        if force or not (mpath.exists() and mpath.stat().st_size >= 500) or (
            fpath.exists() and mpath.exists() and sha256_file(fpath) == sha256_file(mpath)
        ):
            jobs.append([mpath, text, m_voice, m_rate, lang == "vi"])

    print(f"Pending individual voice files: {len(jobs)}", flush=True)
    sem = asyncio.Semaphore(4)
    zero_waves = 0
    for wave in range(1, 35):
        if not jobs:
            break
        if wave >= 3:
            for j in jobs:
                if j[4] and j[1].endswith("?"):
                    j[1] = j[1][:-1] + "."
        results = await asyncio.gather(*(try_one(j, sem) for j in jobs))
        next_jobs = []
        ok_count = 0
        for j, ok in results:
            if ok:
                ok_count += 1
            else:
                next_jobs.append(j)
        print(f"[Wave {wave}] start={len(jobs)} -> ok={ok_count}, remain={len(next_jobs)}", flush=True)
        jobs = next_jobs
        if not jobs:
            break
        if ok_count == 0:
            zero_waves += 1
            wait_s = min(20, 6 * zero_waves)
            print(f"  0 hits; cooling down {wait_s}s...", flush=True)
            await asyncio.sleep(wait_s)
        else:
            zero_waves = 0
            await asyncio.sleep(1.2)

    if jobs:
        raise RuntimeError(f"Still missing after 34 waves ({len(jobs)}): {[j[0].name for j in jobs[:10]]}")

    for it in ITEMS:
        k = it["key"]
        fp = FEMALE_DIR / f"{k}.mp3"
        mp = MALE_DIR / f"{k}.mp3"
        assert fp.exists() and fp.stat().st_size >= 500, f"Missing/small F: {fp}"
        assert mp.exists() and mp.stat().st_size >= 500, f"Missing/small M: {mp}"
        assert sha256_file(fp) != sha256_file(mp), f"Identical F/M hash: {k}"
    print(f"ALL {len(ITEMS)} F+M PAIRS VERIFIED CLEAN!", flush=True)


if __name__ == "__main__":
    asyncio.run(main())
