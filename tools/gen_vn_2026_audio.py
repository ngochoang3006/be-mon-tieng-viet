import asyncio
import hashlib
import os
import pathlib
import sys
import aiohttp
import edge_tts

ROOT = pathlib.Path(__file__).resolve().parent.parent
FEMALE_DIR = ROOT / "audio" / "female"
MALE_DIR = ROOT / "audio" / "male"

ITEMS = [
    # 6 New Vietnamese Grade 1 Stories (st_vn7..12)
    {"key": "story_vn_7", "text": "Sân nhà tỏa bóng mát xanh, Cây xoài ông trỉu quả lành vàng ươm. Hương bay theo gió dịu thơm, Cháu chăm tưới nước sớm hôm nhớ ông."},
    {"key": "story_vn_7_q", "text": "Cây xoài trong sân nhà do ai trồng và quả chín có màu gì?"},
    {"key": "story_vn_7_o1", "text": "Do ông trồng, quả chín vàng ươm"},
    {"key": "story_vn_7_o2", "text": "Do chú rô bốt trồng trên sao Hỏa"},
    {"key": "story_vn_7_o3", "text": "Quả xoài màu tím có tuyết rơi"},

    {"key": "story_vn_8", "text": "Sáng nay mở cặp sách thơm, Bìa xanh phẳng phiu chữ cơm chữ cà. Em nâng niu giữ từng trang, Để trang giấy trắng nở ngàn hoa xinh."},
    {"key": "story_vn_8_q", "text": "Bạn nhỏ nâng niu giữ gìn quyển sách mới như thế nào?"},
    {"key": "story_vn_8_o1", "text": "Giữ bìa phẳng phiu, nâng niu từng trang"},
    {"key": "story_vn_8_o2", "text": "Xé giấy gấp máy bay vứt khắp phòng"},
    {"key": "story_vn_8_o3", "text": "Vẽ bậy mực đen lên bìa sách"},

    {"key": "story_vn_9", "text": "Ngã tư đèn đỏ dừng ngay, Đèn xanh bật sáng nắm tay mẹ hiền. Bước đều vạch trắng bình yên, Bé ngoan đi đúng mọi miền mến thương."},
    {"key": "story_vn_9_q", "text": "Khi qua đường có vạch kẻ trắng, bé đi lúc đèn nào bật sáng?"},
    {"key": "story_vn_9_o1", "text": "Đèn xanh bật sáng và nắm tay mẹ"},
    {"key": "story_vn_9_o2", "text": "Chạy ù qua ngay khi đang đèn đỏ"},
    {"key": "story_vn_9_o3", "text": "Đá bóng giữa ngã tư đông xe"},

    {"key": "story_vn_10", "text": "Chú Mực lông mượt đen tuyền, Trông nhà cẩn thận bạn hiền sớm khuya. Thấy em đi học bước về, Vẫy đuôi mừng rỡ dựa kề bên chân."},
    {"key": "story_vn_10_q", "text": "Thấy bạn nhỏ đi học về, chú chó Mực làm gì?"},
    {"key": "story_vn_10_o1", "text": "Vẫy đuôi mừng rỡ dựa kề bên chân"},
    {"key": "story_vn_10_o2", "text": "Leo lên cây cau hái quả xoài"},
    {"key": "story_vn_10_o3", "text": "Lái xe cứu hỏa đi chơi xa"},

    {"key": "story_vn_11", "text": "Chai nhựa bỏ đúng thùng vàng, Rác tươi vào giỏ gọn gàng xanh tươi. Tắt đèn khóa nước bạn ơi, Cho cây lớn khỏe rạng ngời Trái Đất!"},
    {"key": "story_vn_11_q", "text": "Để bảo vệ Trái Đất xanh sạch, bài thơ khuyên chúng ta làm gì?"},
    {"key": "story_vn_11_o1", "text": "Phân loại rác, tắt đèn và khóa nước"},
    {"key": "story_vn_11_o2", "text": "Mở vòi nước chảy tràn suốt cả đêm"},
    {"key": "story_vn_11_o3", "text": "Vứt chai nhựa xuống dòng sông"},

    {"key": "story_vn_12", "text": "Chiều quê gió thổi rì rào, Cánh diều no gió bay cao lưng trời. Tiếng sáo vi vu gọi mời, Ước mơ bé nhỏ rạng ngời mai sau!"},
    {"key": "story_vn_12_q", "text": "Buổi chiều ở quê, bạn nhỏ thích ngắm gì bay cao trên bầu trời?"},
    {"key": "story_vn_12_o1", "text": "Cánh diều no gió bay cao lưng trời"},
    {"key": "story_vn_12_o2", "text": "Chiếc tàu ngầm lặn dưới đáy biển"},
    {"key": "story_vn_12_o3", "text": "Củ cải trắng dưới lòng đất"},

    # 10 VN Sentences & Punctuation Practice
    {"key": "vi_sent_1", "text": "Hôm nay Bảo Long đi học rất sớm."},
    {"key": "vi_sent_2", "text": "Cậu thích ăn quả táo hay quả cam?"},
    {"key": "vi_sent_3", "text": "Ôi, chú khủng long T-Rex to lớn quá!"},
    {"key": "vi_sent_4", "text": "Mẹ ơi, mấy giờ con đi ngủ ạ?"},
    {"key": "vi_sent_5", "text": "Chúc mừng sinh nhật bạn Bảo Long!"},
    {"key": "vi_sent_6", "text": "Sáng sớm, em thức dậy tự đánh răng sạch sẽ."},
    {"key": "vi_sent_7", "text": "Khi nhận quà từ ông bà, em lễ phép nói Con cảm ơn ạ!"},
    {"key": "vi_sent_8", "text": "Sau cơn mưa rào, bầu trời trở nên thật trong xanh."},
    {"key": "vi_sent_9", "text": "Trên tàu Shinkansen, hành khách giữ trật tự để mọi người nghỉ ngơi."},
    {"key": "vi_sent_10", "text": "Cây xanh cần có đủ nắng ấm và nước sạch để lớn lên."},

    # Math KNTT 2026 Shapes
    {"key": "math_shape_line", "text": "Điểm và Đoạn thẳng. Hai đầu là điểm A và điểm B, nối thẳng tạo thành đoạn thẳng AB."},
    {"key": "math_shape_compare_len", "text": "Dài hơn và ngắn hơn. Đặt hai băng giấy thẳng hàng ở một đầu để xem băng nào dài hơn."},

    # Vietnamese Vowel Pairs
    {"key": "ort_vowel_pair", "text": "Tiếng Việt Lớp 1 có 12 nguyên âm đơn, 17 phụ âm và 3 cặp nguyên âm đôi quan trọng là i a i ê y ê, u a u ô, ưa ươ."},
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
    path, text, voice, rate = job
    tmp = path.with_suffix(".mp3.tmp")
    async with sem:
        try:
            conn = aiohttp.TCPConnector(resolver=aiohttp.ThreadedResolver())
            await asyncio.wait_for(
                edge_tts.Communicate(text, voice, rate=rate, connector=conn, connect_timeout=8, receive_timeout=12).save(str(tmp)),
                timeout=22
            )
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
        text = clean_vi_tts(it["text"])
        fpath = FEMALE_DIR / f"{key}.mp3"
        mpath = MALE_DIR / f"{key}.mp3"
        if force or not (fpath.exists() and fpath.stat().st_size >= 500):
            jobs.append([fpath, text, "vi-VN-HoaiMyNeural", "-6%"])
        if force or not (mpath.exists() and mpath.stat().st_size >= 500) or (
            fpath.exists() and mpath.exists() and sha256_file(fpath) == sha256_file(mpath)
        ):
            jobs.append([mpath, text, "vi-VN-NamMinhNeural", "+0%"])

    print(f"Pending individual voice files: {len(jobs)}", flush=True)
    sem = asyncio.Semaphore(4)
    zero_waves = 0
    for wave in range(1, 35):
        if not jobs:
            break
        if wave >= 3:
            for j in jobs:
                if j[1].endswith("?"):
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
            wait_s = min(15, 4 * zero_waves)
            print(f"  0 hits; cooling down {wait_s}s...", flush=True)
            await asyncio.sleep(wait_s)
        else:
            zero_waves = 0
            await asyncio.sleep(1.0)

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
