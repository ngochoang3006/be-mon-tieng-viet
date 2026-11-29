import asyncio
import hashlib
import os
import pathlib
import random
import sys
import aiohttp
import edge_tts

ROOT = pathlib.Path(__file__).resolve().parent.parent
FEMALE_DIR = ROOT / "audio" / "female"
MALE_DIR = ROOT / "audio" / "male"

ITEMS = [
  {
    "key": "ja_story_1",
    "text": "おじいさんが かぶの たねを まきました。 「あまい あまい かぶに なれ。おおきな かぶに なれ。」 あまくて おおきな、とてつもなく おおきな かぶが できました。 おじいさんは かぶを ぬこうと しました。「うんとこしょ、どっこいしょ。」それでも かぶは ぬけません。 おじいさんは おばあさんを よんで きました。ふたりで ひっぱっても、まだ ぬけません。 おばあさんは まごを よびました。まごが おばあさんを、おばあさんが おじいさんを ひっぱっても、まだ ぬけません。 まごは いぬを よび、いぬは ねこを よび、ねこは 小さな ねずみを よんで きました。 ねずみが ねこを、ねこが いぬを、いぬが まごを、まごが おばあさんを、おばあさんが おじいさんを、おじいさんが かぶを ひっぱって、「うんとこしょ、どっこいしょ。」 とうとう、おおきな かぶは ぬけました！ みんなで よろこんで わらいあいました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_1_l1",
    "text": "おじいさんが かぶの たねを まきました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_1_l2",
    "text": "「あまい あまい かぶに なれ。おおきな かぶに なれ。」",
    "lang": "ja"
  },
  {
    "key": "ja_story_1_l3",
    "text": "あまくて おおきな、とてつもなく おおきな かぶが できました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_1_l4",
    "text": "おじいさんは かぶを ぬこうと しました。「うんとこしょ、どっこいしょ。」それでも かぶは ぬけません。",
    "lang": "ja"
  },
  {
    "key": "ja_story_1_l5",
    "text": "おじいさんは おばあさんを よんで きました。ふたりで ひっぱっても、まだ ぬけません。",
    "lang": "ja"
  },
  {
    "key": "ja_story_1_l6",
    "text": "おばあさんは まごを よびました。まごが おばあさんを、おばあさんが おじいさんを ひっぱっても、まだ ぬけません。",
    "lang": "ja"
  },
  {
    "key": "ja_story_1_l7",
    "text": "まごは いぬを よび、いぬは ねこを よび、ねこは 小さな ねずみを よんで きました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_1_l8",
    "text": "ねずみが ねこを、ねこが いぬを、いぬが まごを、まごが おばあさんを、おばあさんが おじいさんを、おじいさんが かぶを ひっぱって、「うんとこしょ、どっこいしょ。」",
    "lang": "ja"
  },
  {
    "key": "ja_story_1_l9",
    "text": "とうとう、おおきな かぶは ぬけました！ みんなで よろこんで わらいあいました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_1_v1",
    "text": "かぶ",
    "lang": "ja"
  },
  {
    "key": "ja_story_1_v2",
    "text": "ひっぱる",
    "lang": "ja"
  },
  {
    "key": "ja_story_1_v3",
    "text": "ねずみ",
    "lang": "ja"
  },
  {
    "key": "ja_story_1_q",
    "text": "Trong truyện Củ cải khổng lồ, ai là bạn nhỏ cuối cùng tới kéo giúp và nhổ bật được củ cải?",
    "lang": "vi"
  },
  {
    "key": "ja_st1_o1",
    "text": "Chú chuột nhắt (ねずみ)",
    "lang": "vi"
  },
  {
    "key": "ja_st1_o2",
    "text": "Khủng long T-Rex",
    "lang": "vi"
  },
  {
    "key": "ja_st1_o3",
    "text": "Chú voi con",
    "lang": "vi"
  },
  {
    "key": "ja_st1_o4",
    "text": "Sư tử dũng mãnh",
    "lang": "vi"
  },
  {
    "key": "ja_story_1_q2",
    "text": "Mọi người đã hợp sức gọi thêm từng ai ra kéo củ cải theo đúng trình tự nào?",
    "lang": "vi"
  },
  {
    "key": "ja_st1_q2_o1",
    "text": "Ông → Bà → Cháu → Chó → Mèo → Chuột",
    "lang": "vi"
  },
  {
    "key": "ja_st1_q2_o2",
    "text": "Chuột tự nhổ một mình từ đầu",
    "lang": "vi"
  },
  {
    "key": "ja_st1_q2_o3",
    "text": "Hổ và Gấu từ rừng chạy ra kéo giúp",
    "lang": "vi"
  },
  {
    "key": "ja_st1_q2_o4",
    "text": "Dùng xe máy kéo nông trại kéo lên",
    "lang": "vi"
  },
  {
    "key": "ja_story_2",
    "text": "いちねん 二くみの 子どもたちが、こうていで たいそうを して いました。 ふと 空を みあげると、まっ白な おおきな くじらぐもが うかんで いました。 「おーい、こっちへ おいでよ。」子どもたちも くじらぐもも、おたがいに よびあいました。 先生と 子どもたちは てを つないで、「てんまで とどけ、一、二、三！」と ジャンプしました。 さんどめに、とうとう くもに のる ことが できました！ くじらぐもは ぐんぐん 空へ のぼります。 空の うえからは、みんなが すむ まちや 青い うみが 小さく 見えました。 そろそろ おひるに なります。学校から きれいな チャイムの 音が きこえて きました。 子どもたちは くじらぐもに 「さようなら」と 手を ふって、もといた こうていへ おりて きました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_2_l1",
    "text": "いちねん 二くみの 子どもたちが、こうていで たいそうを して いました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_2_l2",
    "text": "ふと 空を みあげると、まっ白な おおきな くじらぐもが うかんで いました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_2_l3",
    "text": "「おーい、こっちへ おいでよ。」子どもたちも くじらぐもも、おたがいに よびあいました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_2_l4",
    "text": "先生と 子どもたちは てを つないで、「てんまで とどけ、一、二、三！」と ジャンプしました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_2_l5",
    "text": "さんどめに、とうとう くもに のる ことが できました！ くじらぐもは ぐんぐん 空へ のぼります。",
    "lang": "ja"
  },
  {
    "key": "ja_story_2_l6",
    "text": "空の うえからは、みんなが すむ まちや 青い うみが 小さく 見えました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_2_l7",
    "text": "そろそろ おひるに なります。学校から きれいな チャイムの 音が きこえて きました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_2_l8",
    "text": "子どもたちは くじらぐもに 「さようなら」と 手を ふって、もといた こうていへ おりて きました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_2_v1",
    "text": "くじら",
    "lang": "ja"
  },
  {
    "key": "ja_story_2_v2",
    "text": "くも",
    "lang": "ja"
  },
  {
    "key": "ja_story_2_v3",
    "text": "たいそう",
    "lang": "ja"
  },
  {
    "key": "ja_story_2_q",
    "text": "Đám mây khổng lồ trên bầu trời sân trường biến thành hình con vật gì để đón các bạn nhỏ bay lên chơi?",
    "lang": "vi"
  },
  {
    "key": "ja_st2_o1",
    "text": "Con cá voi (くじら)",
    "lang": "vi"
  },
  {
    "key": "ja_st2_o2",
    "text": "Xe ô tô con",
    "lang": "vi"
  },
  {
    "key": "ja_st2_o3",
    "text": "Quả táo đỏ",
    "lang": "vi"
  },
  {
    "key": "ja_st2_o4",
    "text": "Con rùa vàng",
    "lang": "vi"
  },
  {
    "key": "ja_story_2_q2",
    "text": "Khi nghe tiếng chuông trường báo giờ trưa vang lên, các bạn nhỏ đã làm gì?",
    "lang": "vi"
  },
  {
    "key": "ja_st2_q2_o1",
    "text": "Vẫy tay chào tạm biệt đám mây và đáp xuống sân trường",
    "lang": "vi"
  },
  {
    "key": "ja_st2_q2_o2",
    "text": "Ngủ quên luôn trên đám mây cả buổi chiều",
    "lang": "vi"
  },
  {
    "key": "ja_st2_q2_o3",
    "text": "Chơi đá bóng ngay trên tầng mây cao",
    "lang": "vi"
  },
  {
    "key": "ja_st2_q2_o4",
    "text": "Ngồi ăn kem cầu vồng cùng bầy chim sẻ",
    "lang": "vi"
  },
  {
    "key": "ja_story_3",
    "text": "むかし、山おくの いっけんやに きこりの ふうふが すんで いました。 まいばん、いたずらな たぬきが やぶの かげから いえの 中を のぞいて いました。 おかみさんが まわす いとぐるまの 「キーカラカラ、キークルクル」という おとが、たぬきは 大すきでした。 ある日、たぬきは きこりの わなに かかって しまいました。きこりは おこって、たぬきを はりに つるしました。 おかみさんは たぬきが かわいそうに なって、なわを ほどいて やりました。たぬきは よろこんで 森へ かえりました。 ふゆが きて、きこりの ふうふは ふもとの むらへ おりました。 はるに なって 山の いえへ もどると、月の ひかりの 中で 「キーカラカラ、キークルクル」と いとぐるまが まわって いました。 たぬきが 糸の たばを 山ほど つむいで、おれいを して くれて いたのです。",
    "lang": "ja"
  },
  {
    "key": "ja_story_3_l1",
    "text": "むかし、山おくの いっけんやに きこりの ふうふが すんで いました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_3_l2",
    "text": "まいばん、いたずらな たぬきが やぶの かげから いえの 中を のぞいて いました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_3_l3",
    "text": "おかみさんが まわす いとぐるまの 「キーカラカラ、キークルクル」という おとが、たぬきは 大すきでした。",
    "lang": "ja"
  },
  {
    "key": "ja_story_3_l4",
    "text": "ある日、たぬきは きこりの わなに かかって しまいました。きこりは おこって、たぬきを はりに つるしました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_3_l5",
    "text": "おかみさんは たぬきが かわいそうに なって、なわを ほどいて やりました。たぬきは よろこんで 森へ かえりました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_3_l6",
    "text": "ふゆが きて、きこりの ふうふは ふもとの むらへ おりました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_3_l7",
    "text": "はるに なって 山の いえへ もどると、月の ひかりの 中で 「キーカラカラ、キークルクル」と いとぐるまが まわって いました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_3_l8",
    "text": "たぬきが 糸の たばを 山ほど つむいで、おれいを して くれて いたのです。",
    "lang": "ja"
  },
  {
    "key": "ja_story_3_v1",
    "text": "たぬき",
    "lang": "ja"
  },
  {
    "key": "ja_story_3_v2",
    "text": "いとぐるま",
    "lang": "ja"
  },
  {
    "key": "ja_story_3_v3",
    "text": "おれい",
    "lang": "ja"
  },
  {
    "key": "ja_story_3_q",
    "text": "Câu chuyện Guồng quay tơ của chú lửng dạy chúng ta bài học gì?",
    "lang": "vi"
  },
  {
    "key": "ja_st3_o1",
    "text": "Biết ơn và chăm chỉ trả ơn",
    "lang": "vi"
  },
  {
    "key": "ja_st3_o2",
    "text": "Lười biếng ngủ cả ngày",
    "lang": "vi"
  },
  {
    "key": "ja_st3_o3",
    "text": "Hay cáu gắt bạn bè",
    "lang": "vi"
  },
  {
    "key": "ja_st3_o4",
    "text": "Nói dối người lớn",
    "lang": "vi"
  },
  {
    "key": "ja_story_3_q2",
    "text": "Khi chú lửng bị mắc bẫy treo lên xà nhà, ai đã thương tình cởi trói giúp chú?",
    "lang": "vi"
  },
  {
    "key": "ja_st3_q2_o1",
    "text": "Vợ của bác tiều phu",
    "lang": "vi"
  },
  {
    "key": "ja_st3_q2_o2",
    "text": "Con sói xám trong rừng",
    "lang": "vi"
  },
  {
    "key": "ja_st3_q2_o3",
    "text": "Chú đại bàng trên núi",
    "lang": "vi"
  },
  {
    "key": "ja_st3_q2_o4",
    "text": "Nhà vua đi ngang qua",
    "lang": "vi"
  },
  {
    "key": "ja_story_4",
    "text": "ぼくと 犬の エルフは、いつも いっしょに おおきく なりました。 ぼくが せが のびるに つれて、エルフは だんだん 年を とって いきました。 ある ころから、エルフは かいだんを のぼるのも つらく なりました。ぼくは エルフを だきかかえて へやへ はこびました。 おふとんの よこに ねむる エルフの おなかを やさしく なでながら、ぼくは まいばん ささやきました。 「エルフ、ぼくは ずうっと ずっと、おまえが 大すきだよ。」エルフは うれしそうに しっぽを ひとふり しました。 ある あさ、目を さますと、エルフは しずかに ねむるように たびだって いました。かぞくみんなが なきました。 となりの うちの 子が あたらしい 子犬を くれようと しましたが、ぼくは 「いまは いいよ」と ことわりました。 だって ぼくは、まいばん エルフに 「ずうっと 大すきだよ」と つたえつづけて きたから、こころは あったかかったのです。",
    "lang": "ja"
  },
  {
    "key": "ja_story_4_l1",
    "text": "ぼくと 犬の エルフは、いつも いっしょに おおきく なりました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_4_l2",
    "text": "ぼくが せが のびるに つれて、エルフは だんだん 年を とって いきました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_4_l3",
    "text": "ある ころから、エルフは かいだんを のぼるのも つらく なりました。ぼくは エルフを だきかかえて へやへ はこびました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_4_l4",
    "text": "おふとんの よこに ねむる エルフの おなかを やさしく なでながら、ぼくは まいばん ささやきました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_4_l5",
    "text": "「エルフ、ぼくは ずうっと ずっと、おまえが 大すきだよ。」エルフは うれしそうに しっぽを ひとふり しました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_4_l6",
    "text": "ある あさ、目を さますと、エルフは しずかに ねむるように たびだって いました。かぞくみんなが なきました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_4_l7",
    "text": "となりの うちの 子が あたらしい 子犬を くれようと しましたが、ぼくは 「いまは いいよ」と ことわりました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_4_l8",
    "text": "だって ぼくは、まいばん エルフに 「ずうっと 大すきだよ」と つたえつづけて きたから、こころは あったかかったのです。",
    "lang": "ja"
  },
  {
    "key": "ja_story_4_v1",
    "text": "大すき",
    "lang": "ja"
  },
  {
    "key": "ja_story_4_v2",
    "text": "しっぽ",
    "lang": "ja"
  },
  {
    "key": "ja_story_4_v3",
    "text": "かぞく",
    "lang": "ja"
  },
  {
    "key": "ja_story_4_q",
    "text": "Cậu bé luôn thì thầm câu nói ấm áp nào với chú chó Elf mỗi tối trước khi đi ngủ?",
    "lang": "vi"
  },
  {
    "key": "ja_st4_o1",
    "text": "Tớ mãi mãi yêu quý bạn!",
    "lang": "vi"
  },
  {
    "key": "ja_st4_o2",
    "text": "Đi mua xe đạp mới nhé!",
    "lang": "vi"
  },
  {
    "key": "ja_st4_o3",
    "text": "Ngoài trời đang mưa to!",
    "lang": "vi"
  },
  {
    "key": "ja_st4_o4",
    "text": "Chuông đồng hồ kêu đấy!",
    "lang": "vi"
  },
  {
    "key": "ja_story_4_q2",
    "text": "Khi chú chó Elf già yếu không leo nổi cầu thang, cậu bé đã làm gì?",
    "lang": "vi"
  },
  {
    "key": "ja_st4_q2_o1",
    "text": "Ôm bế Elf lên phòng ngủ và vuốt ve mỗi tối",
    "lang": "vi"
  },
  {
    "key": "ja_st4_q2_o2",
    "text": "Để Elf ngủ một mình ngoài sân vườn",
    "lang": "vi"
  },
  {
    "key": "ja_st4_q2_o3",
    "text": "Bỏ đi chơi không quan tâm tới Elf nữa",
    "lang": "vi"
  },
  {
    "key": "ja_st4_q2_o4",
    "text": "Đem Elf đi đổi một chú mèo mới",
    "lang": "vi"
  },
  {
    "key": "ja_story_5",
    "text": "がまくんは げんかんの まえで、かなしそうに すわって いました。 どうしたのかと かえるくんが きくと、「ぼくは いちども おてがみを もらったことが ないんだ」と いいました。 かえるくんは いそいで いえへ かえり、がまくんあてに おてがみを かきました。 そして、かたつむりくんに 「この てがみを がまくんに とどけてね」と たのみました。 かえるくんは がまくんの いえへ もどり、「きっと きょう てがみが くるよ」と いっしょに まちました。 ふたりは よっかも まちましたが、なかなか きません。そこで かえるくんは 中みを そっと おしえて あげました。 「しんあいなる がまがえるくん。ぼくは きみが ぼくの しんゆうで あることを うれしく おもっています。」 よっかめの よる、ようやく かたつむりくんが とどけた てがみを よんで、ふたりは とても しあわせに なりました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_5_l1",
    "text": "がまくんは げんかんの まえで、かなしそうに すわって いました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_5_l2",
    "text": "どうしたのかと かえるくんが きくと、「ぼくは いちども おてがみを もらったことが ないんだ」と いいました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_5_l3",
    "text": "かえるくんは いそいで いえへ かえり、がまくんあてに おてがみを かきました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_5_l4",
    "text": "そして、かたつむりくんに 「この てがみを がまくんに とどけてね」と たのみました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_5_l5",
    "text": "かえるくんは がまくんの いえへ もどり、「きっと きょう てがみが くるよ」と いっしょに まちました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_5_l6",
    "text": "ふたりは よっかも まちましたが、なかなか きません。そこで かえるくんは 中みを そっと おしえて あげました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_5_l7",
    "text": "「しんあいなる がまがえるくん。ぼくは きみが ぼくの しんゆうで あることを うれしく おもっています。」",
    "lang": "ja"
  },
  {
    "key": "ja_story_5_l8",
    "text": "よっかめの よる、ようやく かたつむりくんが とどけた てがみを よんで、ふたりは とても しあわせに なりました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_5_v1",
    "text": "てがみ",
    "lang": "ja"
  },
  {
    "key": "ja_story_5_v2",
    "text": "かたつむり",
    "lang": "ja"
  },
  {
    "key": "ja_story_5_v3",
    "text": "しんゆう",
    "lang": "ja"
  },
  {
    "key": "ja_story_5_q1",
    "text": "Vì sao bạn Ếch lại viết thư rồi nhờ chú Ốc Sên mang đến cho Cóc?",
    "lang": "vi"
  },
  {
    "key": "ja_st5_q1_o1",
    "text": "Vì Cóc buồn khi chưa từng nhận được thư bao giờ",
    "lang": "vi"
  },
  {
    "key": "ja_st5_q1_o2",
    "text": "Để mời Cóc đi ăn bánh pizza phô mai",
    "lang": "vi"
  },
  {
    "key": "ja_st5_q1_o3",
    "text": "Để mượn Cóc quyển vở tập viết",
    "lang": "vi"
  },
  {
    "key": "ja_st5_q1_o4",
    "text": "Để dặn Cóc mang theo ô che mưa",
    "lang": "vi"
  },
  {
    "key": "ja_story_5_q2",
    "text": "Trong bức thư, bạn Ếch đã viết điều gì gửi Cóc?",
    "lang": "vi"
  },
  {
    "key": "ja_st5_q2_o1",
    "text": "Tớ rất vui vì cậu là bạn thân của tớ",
    "lang": "vi"
  },
  {
    "key": "ja_st5_q2_o2",
    "text": "Nhớ dậy sớm chạy bộ tập thể dục nhé",
    "lang": "vi"
  },
  {
    "key": "ja_st5_q2_o3",
    "text": "Ngày mai nhớ mang bút chì màu đi học",
    "lang": "vi"
  },
  {
    "key": "ja_st5_q2_o4",
    "text": "Chúc mừng sinh nhật chú mèo hàng xóm",
    "lang": "vi"
  },
  {
    "key": "ja_story_6",
    "text": "むかし、川で せんたくを していた おばあさんの ところに、大きな ももが どんぶらこと ながれて きました。 ももを わると、中から げんきな 男の子が 生まれ、ふうふは 「ももたろう」と 名づけました。 おおきく そだった ももたろうは、村人を こまらせる おにを たいじしに 出かける ことにしました。 おばあさんが つくった 日本一の きびだんごを こしに つけて、ももたろうは たびに 出ました。 とちゅうで であった いぬ、さる、きじは、きびだんごを もらって ももたろうの なかまに なりました。 みんなは 小さな ふねに のって、あらい なみを こえて おにがしまへと むかいました。 いぬは かみつき、さるは ひっかき、きじは 空から つっつき、力を あわせて おにたちに かちました。 うばわれた たからものを とりもどした ももたろうと なかまたちは、おじいさんと おばあさんの もとへ かえりました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_6_l1",
    "text": "むかし、川で せんたくを していた おばあさんの ところに、大きな ももが どんぶらこと ながれて きました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_6_l2",
    "text": "ももを わると、中から げんきな 男の子が 生まれ、ふうふは 「ももたろう」と 名づけました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_6_l3",
    "text": "おおきく そだった ももたろうは、村人を こまらせる おにを たいじしに 出かける ことにしました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_6_l4",
    "text": "おばあさんが つくった 日本一の きびだんごを こしに つけて、ももたろうは たびに 出ました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_6_l5",
    "text": "とちゅうで であった いぬ、さる、きじは、きびだんごを もらって ももたろうの なかまに なりました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_6_l6",
    "text": "みんなは 小さな ふねに のって、あらい なみを こえて おにがしまへと むかいました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_6_l7",
    "text": "いぬは かみつき、さるは ひっかき、きじは 空から つっつき、力を あわせて おにたちに かちました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_6_l8",
    "text": "うばわれた たからものを とりもどした ももたろうと なかまたちは、おじいさんと おばあさんの もとへ かえりました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_6_v1",
    "text": "もも",
    "lang": "ja"
  },
  {
    "key": "ja_story_6_v2",
    "text": "きびだんご",
    "lang": "ja"
  },
  {
    "key": "ja_story_6_v3",
    "text": "なかま",
    "lang": "ja"
  },
  {
    "key": "ja_story_6_q1",
    "text": "Trên đường đi đến Đảo Quỷ, ba người bạn nào đã đi theo giúp đỡ Momotaro?",
    "lang": "vi"
  },
  {
    "key": "ja_st6_q1_o1",
    "text": "Chó, Khỉ và Chim Trĩ",
    "lang": "vi"
  },
  {
    "key": "ja_st6_q1_o2",
    "text": "Mèo, Chuột và Rùa",
    "lang": "vi"
  },
  {
    "key": "ja_st6_q1_o3",
    "text": "Sư tử, Voi và Ngựa vằn",
    "lang": "vi"
  },
  {
    "key": "ja_st6_q1_o4",
    "text": "Cá heo, Cua và Ốc sên",
    "lang": "vi"
  },
  {
    "key": "ja_story_6_q2",
    "text": "Món bánh nào bà lão đã chuẩn bị cho Momotaro mang theo trên đường?",
    "lang": "vi"
  },
  {
    "key": "ja_st6_q2_o1",
    "text": "Bánh kê Kibi-dango",
    "lang": "vi"
  },
  {
    "key": "ja_st6_q2_o2",
    "text": "Mì ramen nóng hổi",
    "lang": "vi"
  },
  {
    "key": "ja_st6_q2_o3",
    "text": "Cơm cuộn cá hồi",
    "lang": "vi"
  },
  {
    "key": "ja_st6_q2_o4",
    "text": "Bánh kem dâu tây",
    "lang": "vi"
  },
  {
    "key": "ja_story_7",
    "text": "どうろには、いろいろな しごとの じどうしゃが はしって います。どんな しごとを するのでしょう。 これは バスや じょうよう車です。人を のせる ために、まどが おおきく つくられて います。 つぎは トラックです。おおきな にもつを はこぶ ために、うしろに ひろい にだいが あります。 トラックの タイヤは、おもい にもつを ささえる ために、ふとくて たくさん ついて います。 こちらは クレーン車です。おもい ものを つりあげる ために、ながく のびる うでが あります。 クレーン車は たおれないように、あしを しっかりと のばして じめんを おさえます。 ほかに しょうぼう車や パトカーなど、みんなの くらしを まもる 車も かつやくして います。 どの じどうしゃも、それぞれの しごとに あわせた たいせつな つくりに なっているのですね。",
    "lang": "ja"
  },
  {
    "key": "ja_story_7_l1",
    "text": "どうろには、いろいろな しごとの じどうしゃが はしって います。どんな しごとを するのでしょう。",
    "lang": "ja"
  },
  {
    "key": "ja_story_7_l2",
    "text": "これは バスや じょうよう車です。人を のせる ために、まどが おおきく つくられて います。",
    "lang": "ja"
  },
  {
    "key": "ja_story_7_l3",
    "text": "つぎは トラックです。おおきな にもつを はこぶ ために、うしろに ひろい にだいが あります。",
    "lang": "ja"
  },
  {
    "key": "ja_story_7_l4",
    "text": "トラックの タイヤは、おもい にもつを ささえる ために、ふとくて たくさん ついて います。",
    "lang": "ja"
  },
  {
    "key": "ja_story_7_l5",
    "text": "こちらは クレーン車です。おもい ものを つりあげる ために、ながく のびる うでが あります。",
    "lang": "ja"
  },
  {
    "key": "ja_story_7_l6",
    "text": "クレーン車は たおれないように、あしを しっかりと のばして じめんを おさえます。",
    "lang": "ja"
  },
  {
    "key": "ja_story_7_l7",
    "text": "ほかに しょうぼう車や パトカーなど、みんなの くらしを まもる 車も かつやくして います。",
    "lang": "ja"
  },
  {
    "key": "ja_story_7_l8",
    "text": "どの じどうしゃも、それぞれの しごとに あわせた たいせつな つくりに なっているのですね。",
    "lang": "ja"
  },
  {
    "key": "ja_story_7_v1",
    "text": "じどうしゃ",
    "lang": "ja"
  },
  {
    "key": "ja_story_7_v2",
    "text": "トラック",
    "lang": "ja"
  },
  {
    "key": "ja_story_7_v3",
    "text": "クレーンしゃ",
    "lang": "ja"
  },
  {
    "key": "ja_story_7_q1",
    "text": "Xe tải (トラック) có bộ phận đặc biệt nào để chở hàng hóa nặng?",
    "lang": "vi"
  },
  {
    "key": "ja_st7_q1_o1",
    "text": "Thùng hàng rộng và bánh xe to khỏe",
    "lang": "vi"
  },
  {
    "key": "ja_st7_q1_o2",
    "text": "Đôi cánh trắng để bay trên mây",
    "lang": "vi"
  },
  {
    "key": "ja_st7_q1_o3",
    "text": "Cầu trượt nước ở phía sau",
    "lang": "vi"
  },
  {
    "key": "ja_st7_q1_o4",
    "text": "Cánh buồm lớn để ra khơi",
    "lang": "vi"
  },
  {
    "key": "ja_story_7_q2",
    "text": "Xe cần cẩu (クレーンしゃ) dùng bộ phận nào để nhấc vật nặng lên cao an toàn?",
    "lang": "vi"
  },
  {
    "key": "ja_st7_q2_o1",
    "text": "Cánh tay cần cẩu vươn dài và chân trụ vững",
    "lang": "vi"
  },
  {
    "key": "ja_st7_q2_o2",
    "text": "Chiếc còi báo thức phát nhạc",
    "lang": "vi"
  },
  {
    "key": "ja_st7_q2_o3",
    "text": "Chùm bóng bay khổng lồ",
    "lang": "vi"
  },
  {
    "key": "ja_st7_q2_o4",
    "text": "Chiếc thìa nhỏ xúc kem",
    "lang": "vi"
  },
  {
    "key": "ja_story_8",
    "text": "どうぶつの あかちゃんは、生まれた ばかりの ころ、どんな ようすを しているのでしょうか。 ライオンの あかちゃんは、とても 小さく 生まれます。まだ 目も 見えず、耳も よく きこえません。 おちちを のんで すくすく そだち、いっかげつくらいで ようやく あるけるように なります。 しまうまの あかちゃんは、生まれた ばかりでも、とても 大きく りっぱな しまもようが あります。 てきに おそわれても すぐ にげられるように、生まれて いちじかんも たたずに 立ちあがって あるきます。 カンガルーの あかちゃんは、なんと おやゆびの さきほどの 小ささで 生まれます。 あかちゃんは じぶんで おかあさんの ふくろの 中へ はいり、その中で おちちを のんで そだちます。 おなじ あかちゃんでも、生きる ばしょに あわせて 生まれたときの すがたが ちがうのですね。",
    "lang": "ja"
  },
  {
    "key": "ja_story_8_l1",
    "text": "どうぶつの あかちゃんは、生まれた ばかりの ころ、どんな ようすを しているのでしょうか。",
    "lang": "ja"
  },
  {
    "key": "ja_story_8_l2",
    "text": "ライオンの あかちゃんは、とても 小さく 生まれます。まだ 目も 見えず、耳も よく きこえません。",
    "lang": "ja"
  },
  {
    "key": "ja_story_8_l3",
    "text": "おちちを のんで すくすく そだち、いっかげつくらいで ようやく あるけるように なります。",
    "lang": "ja"
  },
  {
    "key": "ja_story_8_l4",
    "text": "しまうまの あかちゃんは、生まれた ばかりでも、とても 大きく りっぱな しまもようが あります。",
    "lang": "ja"
  },
  {
    "key": "ja_story_8_l5",
    "text": "てきに おそわれても すぐ にげられるように、生まれて いちじかんも たたずに 立ちあがって あるきます。",
    "lang": "ja"
  },
  {
    "key": "ja_story_8_l6",
    "text": "カンガルーの あかちゃんは、なんと おやゆびの さきほどの 小ささで 生まれます。",
    "lang": "ja"
  },
  {
    "key": "ja_story_8_l7",
    "text": "あかちゃんは じぶんで おかあさんの ふくろの 中へ はいり、その中で おちちを のんで そだちます。",
    "lang": "ja"
  },
  {
    "key": "ja_story_8_l8",
    "text": "おなじ あかちゃんでも、生きる ばしょに あわせて 生まれたときの すがたが ちがうのですね。",
    "lang": "ja"
  },
  {
    "key": "ja_story_8_v1",
    "text": "あかちゃん",
    "lang": "ja"
  },
  {
    "key": "ja_story_8_v2",
    "text": "しまうま",
    "lang": "ja"
  },
  {
    "key": "ja_story_8_v3",
    "text": "ふくろ",
    "lang": "ja"
  },
  {
    "key": "ja_story_8_q1",
    "text": "Loài nào mới sinh ra đã đứng dậy đi được trong chưa đầy một giờ để tránh kẻ thù?",
    "lang": "vi"
  },
  {
    "key": "ja_st8_q1_o1",
    "text": "Em bé Ngựa Vằn (しまうま)",
    "lang": "vi"
  },
  {
    "key": "ja_st8_q1_o2",
    "text": "Em bé Sư Tử mới sinh",
    "lang": "vi"
  },
  {
    "key": "ja_st8_q1_o3",
    "text": "Em bé Kangaroo nhỏ xíu",
    "lang": "vi"
  },
  {
    "key": "ja_st8_q1_o4",
    "text": "Chim cánh cụt bé nhỏ",
    "lang": "vi"
  },
  {
    "key": "ja_story_8_q2",
    "text": "Em bé Kangaroo mới sinh nhỏ chừng nào và lớn lên ở đâu?",
    "lang": "vi"
  },
  {
    "key": "ja_st8_q2_o1",
    "text": "Nhỏ bằng đầu ngón tay cái và lớn trong túi bụng mẹ",
    "lang": "vi"
  },
  {
    "key": "ja_st8_q2_o2",
    "text": "To bằng quả dưa hấu và ngủ trên cây cao",
    "lang": "vi"
  },
  {
    "key": "ja_st8_q2_o3",
    "text": "Bơi ngay xuống biển cùng đàn cá voi",
    "lang": "vi"
  },
  {
    "key": "ja_st8_q2_o4",
    "text": "Bay ngay lên tận tầng mây xanh",
    "lang": "vi"
  },
  {
    "key": "ja_story_9",
    "text": "むかし、こころの やさしい おじいさんが 山へ しばかりに 出かけました。 おひるに なって おむすびを たべようとしたら、ひとつ コロコロと あなの 中へ おちて しまいました。 すると あなの そこから 「おむすび ころりん すっとんとん！」と かわいい うたごえが きこえました。 おじいさんが ふしぎに おもって のぞきこむと、うっかり じぶんも あなに おちて しまいました。 あなの 中では ねずみたちが おむすびの おれいに おもちを ついて、ごちそうして くれました。 かえりぎわ、ねずみたちは おじいさんに こばんの つまった おみやげの つづらを わたしました。 それを きいた よくばりな となりのおじいさんは、わざと おむすびを おとして あなへ とびこみました。 よくばりおじいさんが ねこの なきまねを したため、ねずみたちは あかりを けし、まっくらに なって しまいました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_9_l1",
    "text": "むかし、こころの やさしい おじいさんが 山へ しばかりに 出かけました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_9_l2",
    "text": "おひるに なって おむすびを たべようとしたら、ひとつ コロコロと あなの 中へ おちて しまいました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_9_l3",
    "text": "すると あなの そこから 「おむすび ころりん すっとんとん！」と かわいい うたごえが きこえました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_9_l4",
    "text": "おじいさんが ふしぎに おもって のぞきこむと、うっかり じぶんも あなに おちて しまいました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_9_l5",
    "text": "あなの 中では ねずみたちが おむすびの おれいに おもちを ついて、ごちそうして くれました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_9_l6",
    "text": "かえりぎわ、ねずみたちは おじいさんに こばんの つまった おみやげの つづらを わたしました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_9_l7",
    "text": "それを きいた よくばりな となりのおじいさんは、わざと おむすびを おとして あなへ とびこみました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_9_l8",
    "text": "よくばりおじいさんが ねこの なきまねを したため、ねずみたちは あかりを けし、まっくらに なって しまいました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_9_v1",
    "text": "おむすび",
    "lang": "ja"
  },
  {
    "key": "ja_story_9_v2",
    "text": "あな",
    "lang": "ja"
  },
  {
    "key": "ja_story_9_v3",
    "text": "よくばり",
    "lang": "ja"
  },
  {
    "key": "ja_story_9_q1",
    "text": "Đàn chuột nhắt dưới hang đã hát câu gì khi nhận được nắm cơm của ông lão tốt bụng?",
    "lang": "vi"
  },
  {
    "key": "ja_st9_q1_o1",
    "text": "Cơm nắm lăn tròn, lăn tọt xuống đây!",
    "lang": "vi"
  },
  {
    "key": "ja_st9_q1_o2",
    "text": "Tên lửa chuẩn bị bay lên mặt trăng!",
    "lang": "vi"
  },
  {
    "key": "ja_st9_q1_o3",
    "text": "Trời ngoài kia sắp đổ cơn mưa rào!",
    "lang": "vi"
  },
  {
    "key": "ja_st9_q1_o4",
    "text": "Tàu hỏa chuẩn bị rời khỏi nhà ga!",
    "lang": "vi"
  },
  {
    "key": "ja_story_9_q2",
    "text": "Vì sao ông hàng xóm tham lam cuối cùng không nhận được phần quà nào?",
    "lang": "vi"
  },
  {
    "key": "ja_st9_q2_o1",
    "text": "Vì tham lam giả tiếng mèo kêu dọa đàn chuột",
    "lang": "vi"
  },
  {
    "key": "ja_st9_q2_o2",
    "text": "Vì ông ấy đi lạc đường trong rừng sâu",
    "lang": "vi"
  },
  {
    "key": "ja_st9_q2_o3",
    "text": "Vì ông ấy quên mang theo cơm nắm",
    "lang": "vi"
  },
  {
    "key": "ja_st9_q2_o4",
    "text": "Vì trời đã tối muộn mất rồi",
    "lang": "vi"
  },
  {
    "key": "ja_story_10",
    "text": "ある日、かにが ひろった おむすびを、ずるい さるが 「かきの たね」と とりかえました。 かには たねを うえて、「はやく めを だせ かきの たね」と まいにち たいせつに せわを しました。 やがて りっぱな かきの 木に あまい みが たくさん なりましたが、かには 木に のぼれません。 さるが 木に のぼって、じぶんだけ あまい みを たべ、かたくて 青い みを かにに ぶつけました。 けがをした かにの ために、うす、くり、はちが なかまに なって たちあがりました。 みんなは さるの いえへ 入り、それぞれの ばしょに かくれて さるが かえるのを まちました。 かえってきた さるは、くりに おどろき、はちに おわれ、やねから おりた うすに おさえられました。 さるは こころから ごめんなさいと あやまり、みんなは なかよく かきの みを わけあって たべました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_10_l1",
    "text": "ある日、かにが ひろった おむすびを、ずるい さるが 「かきの たね」と とりかえました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_10_l2",
    "text": "かには たねを うえて、「はやく めを だせ かきの たね」と まいにち たいせつに せわを しました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_10_l3",
    "text": "やがて りっぱな かきの 木に あまい みが たくさん なりましたが、かには 木に のぼれません。",
    "lang": "ja"
  },
  {
    "key": "ja_story_10_l4",
    "text": "さるが 木に のぼって、じぶんだけ あまい みを たべ、かたくて 青い みを かにに ぶつけました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_10_l5",
    "text": "けがをした かにの ために、うす、くり、はちが なかまに なって たちあがりました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_10_l6",
    "text": "みんなは さるの いえへ 入り、それぞれの ばしょに かくれて さるが かえるのを まちました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_10_l7",
    "text": "かえってきた さるは、くりに おどろき、はちに おわれ、やねから おりた うすに おさえられました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_10_l8",
    "text": "さるは こころから ごめんなさいと あやまり、みんなは なかよく かきの みを わけあって たべました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_10_v1",
    "text": "かに",
    "lang": "ja"
  },
  {
    "key": "ja_story_10_v2",
    "text": "かき",
    "lang": "ja"
  },
  {
    "key": "ja_story_10_v3",
    "text": "なかよく",
    "lang": "ja"
  },
  {
    "key": "ja_story_10_q1",
    "text": "Chú Khỉ đã đổi thứ gì lấy nắm cơm của chú Cua rồi ném quả xanh làm đau bạn?",
    "lang": "vi"
  },
  {
    "key": "ja_st10_q1_o1",
    "text": "Hạt hồng khô (かきの たね)",
    "lang": "vi"
  },
  {
    "key": "ja_st10_q1_o2",
    "text": "Hạt hoa hướng dương",
    "lang": "vi"
  },
  {
    "key": "ja_st10_q1_o3",
    "text": "Quả dưa hấu tròn to",
    "lang": "vi"
  },
  {
    "key": "ja_st10_q1_o4",
    "text": "Quả bóng bay màu đỏ",
    "lang": "vi"
  },
  {
    "key": "ja_story_10_q2",
    "text": "Những người bạn nào đã hợp sức giúp chú Cua dạy cho Khỉ một bài học?",
    "lang": "vi"
  },
  {
    "key": "ja_st10_q2_o1",
    "text": "Hạt Dẻ, Ong Vàng và Cối Đá",
    "lang": "vi"
  },
  {
    "key": "ja_st10_q2_o2",
    "text": "Cá mập và Bạch tuộc đại dương",
    "lang": "vi"
  },
  {
    "key": "ja_st10_q2_o3",
    "text": "Khủng long và Rồng phun lửa",
    "lang": "vi"
  },
  {
    "key": "ja_st10_q2_o4",
    "text": "Đoàn tàu hỏa và Xe buýt",
    "lang": "vi"
  },
  {
    "key": "ja_story_11",
    "text": "くまさんが 山の ほそみちで、大きな ふくろを みつけました。 ふくろの 中には、ちいさな 花の たねが ぎっしり はいって いました。 ふくろに ちいさな あなが あいて おり、たねが ひとつ ひとつ おちました。 やがて ふゆが きて、やまの みちにも しろい ゆきが ふりました。 あたたかい はるが きて、みちに きれいな 花が いっぱい さきました。 くまさんも りすさんも、ながい 花の みちを みて よろこびました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_11_l1",
    "text": "くまさんが 山の ほそみちで、大きな ふくろを みつけました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_11_l2",
    "text": "ふくろの 中には、ちいさな 花の たねが ぎっしり はいって いました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_11_l3",
    "text": "ふくろに ちいさな あなが あいて おり、たねが ひとつ ひとつ おちました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_11_l4",
    "text": "やがて ふゆが きて、やまの みちにも しろい ゆきが ふりました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_11_l5",
    "text": "あたたかい はるが きて、みちに きれいな 花が いっぱい さきました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_11_l6",
    "text": "くまさんも りすさんも、ながい 花の みちを みて よろこびました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_11_v1",
    "text": "くまさん",
    "lang": "ja"
  },
  {
    "key": "ja_story_11_v2",
    "text": "はなの たね",
    "lang": "ja"
  },
  {
    "key": "ja_story_11_v3",
    "text": "はる",
    "lang": "ja"
  },
  {
    "key": "ja_story_11_q1",
    "text": "Trong chiếc bao lớn mà chú Gấu nhặt được trên đường núi có chứa thứ gì?",
    "lang": "vi"
  },
  {
    "key": "ja_st11_q1_o1",
    "text": "Những hạt giống hoa bé xíu",
    "lang": "vi"
  },
  {
    "key": "ja_st11_q1_o2",
    "text": "Những viên sỏi nặng trịch",
    "lang": "vi"
  },
  {
    "key": "ja_st11_q1_o3",
    "text": "Toàn là tuyết trắng lạnh giá",
    "lang": "vi"
  },
  {
    "key": "ja_st11_q1_o4",
    "text": "Những món đồ chơi bằng gỗ",
    "lang": "vi"
  },
  {
    "key": "ja_story_11_q2",
    "text": "Vì sao đến mùa xuân cả con đường núi lại nở đầy hoa rực rỡ?",
    "lang": "vi"
  },
  {
    "key": "ja_st11_q2_o1",
    "text": "Vì hạt hoa rơi qua lỗ thủng của bao đã nảy mầm nở hoa",
    "lang": "vi"
  },
  {
    "key": "ja_st11_q2_o2",
    "text": "Vì chú Sóc tự vẽ hoa lên mặt đất",
    "lang": "vi"
  },
  {
    "key": "ja_st11_q2_o3",
    "text": "Vì gió thổi hoa giả từ thành phố bay về",
    "lang": "vi"
  },
  {
    "key": "ja_st11_q2_o4",
    "text": "Vì cơn bão thổi hoa rơi rụng khắp nơi",
    "lang": "vi"
  },
  {
    "key": "ja_story_12",
    "text": "やさしい うらしまたろうが、はまべで ちいさな かめを たすけました。 おれいに 大きな かめが きて、たろうを うみの 中へ つれて いきました。 うみの そこには、きらきら ひかる りゅうぐうじょうが ありました。 おとひめさまや さかなたちが、たのしい うたと おどりで むかえて くれました。 「そろそろ いえへ かえります。」たろうは おみやげに たまてばこを もらいました。 「この はこは けっして あけないでね」と、おとひめさまは やさしく いいました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_12_l1",
    "text": "やさしい うらしまたろうが、はまべで ちいさな かめを たすけました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_12_l2",
    "text": "おれいに 大きな かめが きて、たろうを うみの 中へ つれて いきました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_12_l3",
    "text": "うみの そこには、きらきら ひかる りゅうぐうじょうが ありました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_12_l4",
    "text": "おとひめさまや さかなたちが、たのしい うたと おどりで むかえて くれました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_12_l5",
    "text": "「そろそろ いえへ かえります。」たろうは おみやげに たまてばこを もらいました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_12_l6",
    "text": "「この はこは けっして あけないでね」と、おとひめさまは やさしく いいました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_12_v1",
    "text": "かめ",
    "lang": "ja"
  },
  {
    "key": "ja_story_12_v2",
    "text": "うみの なか",
    "lang": "ja"
  },
  {
    "key": "ja_story_12_v3",
    "text": "たまてばこ",
    "lang": "ja"
  },
  {
    "key": "ja_story_12_q1",
    "text": "Urashima Taro đã cứu con vật nào bên bờ biển để rồi được đưa xuống Thủy Cung?",
    "lang": "vi"
  },
  {
    "key": "ja_st12_q1_o1",
    "text": "Chú rùa biển nhỏ",
    "lang": "vi"
  },
  {
    "key": "ja_st12_q1_o2",
    "text": "Sư tử bờm vàng",
    "lang": "vi"
  },
  {
    "key": "ja_st12_q1_o3",
    "text": "Cáo nhỏ trên núi",
    "lang": "vi"
  },
  {
    "key": "ja_st12_q1_o4",
    "text": "Ếch xanh bên ao bèo",
    "lang": "vi"
  },
  {
    "key": "ja_story_12_q2",
    "text": "Trước khi Taro ra về, công chúa Otohime đã dặn cậu điều gì về hộp quà Tamatebako?",
    "lang": "vi"
  },
  {
    "key": "ja_st12_q2_o1",
    "text": "Đừng bao giờ mở chiếc hộp đó ra",
    "lang": "vi"
  },
  {
    "key": "ja_st12_q2_o2",
    "text": "Hãy ném hộp xuống nước ngay",
    "lang": "vi"
  },
  {
    "key": "ja_st12_q2_o3",
    "text": "Bên trong là bánh kem sô-cô-la",
    "lang": "vi"
  },
  {
    "key": "ja_st12_q2_o4",
    "text": "Chiếc hộp sẽ biến thành tên lửa",
    "lang": "vi"
  },
  {
    "key": "ja_story_13",
    "text": "おおみそかの 日、おじいさんは かさを うりに まちへ でかけました。 けれど かさは ひとつも うれず、しろい ゆきが ふりだしました。 かえりみちに、ろくたいの おじぞうさまが ゆきを あびて 立って いました。 おじいさんは いつつの かさと、じぶんの てぬぐいを かぶせて あげました。 その よる、そとから 「エンヤコラ、エンヤコラ」と うたが きこえました。 とをあけると、おれいの おもちや ごちそうが どっさり おいて ありました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_13_l1",
    "text": "おおみそかの 日、おじいさんは かさを うりに まちへ でかけました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_13_l2",
    "text": "けれど かさは ひとつも うれず、しろい ゆきが ふりだしました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_13_l3",
    "text": "かえりみちに、ろくたいの おじぞうさまが ゆきを あびて 立って いました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_13_l4",
    "text": "おじいさんは いつつの かさと、じぶんの てぬぐいを かぶせて あげました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_13_l5",
    "text": "その よる、そとから 「エンヤコラ、エンヤコラ」と うたが きこえました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_13_l6",
    "text": "とをあけると、おれいの おもちや ごちそうが どっさり おいて ありました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_13_v1",
    "text": "かさ",
    "lang": "ja"
  },
  {
    "key": "ja_story_13_v2",
    "text": "ゆき",
    "lang": "ja"
  },
  {
    "key": "ja_story_13_v3",
    "text": "おもち",
    "lang": "ja"
  },
  {
    "key": "ja_story_13_q1",
    "text": "Khi thấy 6 tượng Jizo đứng giữa trời tuyết rét mướt, ông lão tốt bụng đã làm gì?",
    "lang": "vi"
  },
  {
    "key": "ja_st13_q1_o1",
    "text": "Đội 5 chiếc nón lá và khăn của mình cho cả 6 tượng",
    "lang": "vi"
  },
  {
    "key": "ja_st13_q1_o2",
    "text": "Chạy thẳng về nhà đóng chặt cửa lại",
    "lang": "vi"
  },
  {
    "key": "ja_st13_q1_o3",
    "text": "Nặn thêm một người tuyết ở bên cạnh",
    "lang": "vi"
  },
  {
    "key": "ja_st13_q1_o4",
    "text": "Đem nón lá ra sông thả trôi theo nước",
    "lang": "vi"
  },
  {
    "key": "ja_story_13_q2",
    "text": "Để trả ơn ông lão, các tượng Jizo đã mang tặng món quà gì trước cửa nhà?",
    "lang": "vi"
  },
  {
    "key": "ja_st13_q2_o1",
    "text": "Rất nhiều bánh mochi và đồ ăn ngon đón Tết",
    "lang": "vi"
  },
  {
    "key": "ja_st13_q2_o2",
    "text": "Một chiếc xe đạp thể thao màu đỏ",
    "lang": "vi"
  },
  {
    "key": "ja_st13_q2_o3",
    "text": "Một cây đàn ghita điện lấp lánh",
    "lang": "vi"
  },
  {
    "key": "ja_st13_q2_o4",
    "text": "Sáu cặp kính râm đi biển mùa hè",
    "lang": "vi"
  },
  {
    "key": "ja_story_14",
    "text": "よるに なりました。おうちも 木も、しずかに ねむって います。 おや、やねの うえが なんだか あかるく なって きましたよ。 おつきさまが でました。「こんばんは！」にこにこ わらって います。 たいへん！ くろい くもさんが きて、おつきさまを かくして しまいました。 くもさんは 「ごめんね、バイバイ」と とおくの 空へ いって しまいました。 にこにこ おつきさまが また でました。「みなさん、こんばんは！」",
    "lang": "ja"
  },
  {
    "key": "ja_story_14_l1",
    "text": "よるに なりました。おうちも 木も、しずかに ねむって います。",
    "lang": "ja"
  },
  {
    "key": "ja_story_14_l2",
    "text": "おや、やねの うえが なんだか あかるく なって きましたよ。",
    "lang": "ja"
  },
  {
    "key": "ja_story_14_l3",
    "text": "おつきさまが でました。「こんばんは！」にこにこ わらって います。",
    "lang": "ja"
  },
  {
    "key": "ja_story_14_l4",
    "text": "たいへん！ くろい くもさんが きて、おつきさまを かくして しまいました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_14_l5",
    "text": "くもさんは 「ごめんね、バイバイ」と とおくの 空へ いって しまいました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_14_l6",
    "text": "にこにこ おつきさまが また でました。「みなさん、こんばんは！」",
    "lang": "ja"
  },
  {
    "key": "ja_story_14_v1",
    "text": "おつきさま",
    "lang": "ja"
  },
  {
    "key": "ja_story_14_v2",
    "text": "こんばんは",
    "lang": "ja"
  },
  {
    "key": "ja_story_14_v3",
    "text": "くも",
    "lang": "ja"
  },
  {
    "key": "ja_story_14_q1",
    "text": "Ai đã bay ngang qua làm khuất mặt Ông Trăng tròn một lúc rồi xin lỗi bay đi?",
    "lang": "vi"
  },
  {
    "key": "ja_st14_q1_o1",
    "text": "Bạn đám mây đen",
    "lang": "vi"
  },
  {
    "key": "ja_st14_q1_o2",
    "text": "Chiếc máy bay phản lực",
    "lang": "vi"
  },
  {
    "key": "ja_st14_q1_o3",
    "text": "Chú rồng lửa khổng lồ",
    "lang": "vi"
  },
  {
    "key": "ja_st14_q1_o4",
    "text": "Cánh diều giấy màu xanh",
    "lang": "vi"
  },
  {
    "key": "ja_story_14_q2",
    "text": "Câu chào thân thiện mà Ông Trăng nói khi mọc lên trên mái nhà là gì?",
    "lang": "vi"
  },
  {
    "key": "ja_st14_q2_o1",
    "text": "Konbanwa! (Chào buổi tối!)",
    "lang": "vi"
  },
  {
    "key": "ja_st14_q2_o2",
    "text": "Ohayou! (Chào buổi sáng!)",
    "lang": "vi"
  },
  {
    "key": "ja_st14_q2_o3",
    "text": "Itadakimasu! (Chúc ngon miệng!)",
    "lang": "vi"
  },
  {
    "key": "ja_st14_q2_o4",
    "text": "Ittekimasu! (Con đi học đây!)",
    "lang": "vi"
  },
  {
    "key": "ja_story_15",
    "text": "青い うみの 中では、いきものが 上手に かくれんぼを して います。 えびの なかまは、からだの いろが 水のように すきとおって います。 だから みずの 中を およいでも、すぐには みつかりません。 かれいという さかなは、すなの うえに すなを かけて かくれます。 たこは いわや かいそうと おなじ いろに からだを かえます。 みんな てきから みを まもる ために、うみで かくれているのですね。",
    "lang": "ja"
  },
  {
    "key": "ja_story_15_l1",
    "text": "青い うみの 中では、いきものが 上手に かくれんぼを して います。",
    "lang": "ja"
  },
  {
    "key": "ja_story_15_l2",
    "text": "えびの なかまは、からだの いろが 水のように すきとおって います。",
    "lang": "ja"
  },
  {
    "key": "ja_story_15_l3",
    "text": "だから みずの 中を およいでも、すぐには みつかりません。",
    "lang": "ja"
  },
  {
    "key": "ja_story_15_l4",
    "text": "かれいという さかなは、すなの うえに すなを かけて かくれます。",
    "lang": "ja"
  },
  {
    "key": "ja_story_15_l5",
    "text": "たこは いわや かいそうと おなじ いろに からだを かえます。",
    "lang": "ja"
  },
  {
    "key": "ja_story_15_l6",
    "text": "みんな てきから みを まもる ために、うみで かくれているのですね。",
    "lang": "ja"
  },
  {
    "key": "ja_story_15_v1",
    "text": "かくれんぼ",
    "lang": "ja"
  },
  {
    "key": "ja_story_15_v2",
    "text": "えび",
    "lang": "ja"
  },
  {
    "key": "ja_story_15_v3",
    "text": "たこ",
    "lang": "ja"
  },
  {
    "key": "ja_story_15_q1",
    "text": "Bạch tuộc (たこ) trốn tìm dưới đáy biển bằng cách tài tình nào?",
    "lang": "vi"
  },
  {
    "key": "ja_st15_q1_o1",
    "text": "Đổi màu cơ thể giống hệt tảng đá và rong biển",
    "lang": "vi"
  },
  {
    "key": "ja_st15_q1_o2",
    "text": "Trèo lên ngọn cây dừa trên đảo hoang",
    "lang": "vi"
  },
  {
    "key": "ja_st15_q1_o3",
    "text": "Chui vào đắp chăn bông ngủ trong nhà",
    "lang": "vi"
  },
  {
    "key": "ja_st15_q1_o4",
    "text": "Bay vút lên bầu trời cùng trực thăng",
    "lang": "vi"
  },
  {
    "key": "ja_story_15_q2",
    "text": "Vì sao các loài Tôm, Cá bơn và Bạch tuộc đều khéo léo ẩn mình dưới biển?",
    "lang": "vi"
  },
  {
    "key": "ja_st15_q2_o1",
    "text": "Để tự bảo vệ mình an toàn trước kẻ thù săn mồi",
    "lang": "vi"
  },
  {
    "key": "ja_st15_q2_o2",
    "text": "Vì chúng đang thi chạy đua trên cạn",
    "lang": "vi"
  },
  {
    "key": "ja_st15_q2_o3",
    "text": "Để xếp hàng mua vé xem phim hoạt hình",
    "lang": "vi"
  },
  {
    "key": "ja_st15_q2_o4",
    "text": "Vì nước biển biến thành băng tuyết",
    "lang": "vi"
  },
  {
    "key": "ja_story_16",
    "text": "小さな あおむしが、みどりの はっぱの うえで 生まれました。 まいにち おいしい はっぱを モリモリ たべて、おおきく なります。 やがて あおむしは、じぶんの いえの 「さなぎ」を つくりました。 さなぎの 中で ゆっくり ねむって、じっと はるを まちました。 ある あたたかい 日、さなぎが われて きれいな ちょうちょが でました！ はねを ひろげて、赤や きいろの 花の 上を たのしく とびました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_16_l1",
    "text": "小さな あおむしが、みどりの はっぱの うえで 生まれました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_16_l2",
    "text": "まいにち おいしい はっぱを モリモリ たべて、おおきく なります。",
    "lang": "ja"
  },
  {
    "key": "ja_story_16_l3",
    "text": "やがて あおむしは、じぶんの いえの 「さなぎ」を つくりました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_16_l4",
    "text": "さなぎの 中で ゆっくり ねむって、じっと はるを まちました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_16_l5",
    "text": "ある あたたかい 日、さなぎが われて きれいな ちょうちょが でました！",
    "lang": "ja"
  },
  {
    "key": "ja_story_16_l6",
    "text": "はねを ひろげて、赤や きいろの 花の 上を たのしく とびました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_16_v1",
    "text": "あおむし",
    "lang": "ja"
  },
  {
    "key": "ja_story_16_v2",
    "text": "さなぎ",
    "lang": "ja"
  },
  {
    "key": "ja_story_16_v3",
    "text": "ちょうちょ",
    "lang": "ja"
  },
  {
    "key": "ja_story_16_q1",
    "text": "Trước khi biến thành chú Bướm xinh đẹp, Sâu Xanh đã ngủ yên ở bên trong cái gì?",
    "lang": "vi"
  },
  {
    "key": "ja_st16_q1_o1",
    "text": "Chiếc kén (さなぎ) do sâu tự tạo",
    "lang": "vi"
  },
  {
    "key": "ja_st16_q1_o2",
    "text": "Vỏ ốc sên ở ngoài bãi biển",
    "lang": "vi"
  },
  {
    "key": "ja_st16_q1_o3",
    "text": "Ngôi nhà gạch đỏ hai tầng",
    "lang": "vi"
  },
  {
    "key": "ja_st16_q1_o4",
    "text": "Thùng giấy chở hàng hóa",
    "lang": "vi"
  },
  {
    "key": "ja_story_16_q2",
    "text": "Món ăn yêu thích giúp Sâu Xanh lớn nhanh mỗi ngày là gì?",
    "lang": "vi"
  },
  {
    "key": "ja_st16_q2_o1",
    "text": "Những chiếc lá xanh non",
    "lang": "vi"
  },
  {
    "key": "ja_st16_q2_o2",
    "text": "Bánh mì kẹp thịt bò",
    "lang": "vi"
  },
  {
    "key": "ja_st16_q2_o3",
    "text": "Kem ốc quế vị sô-cô-la",
    "lang": "vi"
  },
  {
    "key": "ja_st16_q2_o4",
    "text": "Phô mai vàng của đàn chuột",
    "lang": "vi"
  },
  {
    "key": "ja_story_17",
    "text": "きょうは えんそくの 日！ おかあさんが おべんとうを つくって くれました。 ふたを あけると、しろい おにぎりが ふたつ ならんで います。 サクサクの エビフライと、まっ赤な ミニトマトも はいって います。 みどりの ブロッコリーは、ちいさな 森の 木の ように みえます。 ともだちと いっしょに、手を あわせて 「いただきます！」と いいました。 のこさず ピカピカに たべて、「ごちそうさまでした」と おれいを いいました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_17_l1",
    "text": "きょうは えんそくの 日！ おかあさんが おべんとうを つくって くれました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_17_l2",
    "text": "ふたを あけると、しろい おにぎりが ふたつ ならんで います。",
    "lang": "ja"
  },
  {
    "key": "ja_story_17_l3",
    "text": "サクサクの エビフライと、まっ赤な ミニトマトも はいって います。",
    "lang": "ja"
  },
  {
    "key": "ja_story_17_l4",
    "text": "みどりの ブロッコリーは、ちいさな 森の 木の ように みえます。",
    "lang": "ja"
  },
  {
    "key": "ja_story_17_l5",
    "text": "ともだちと いっしょに、手を あわせて 「いただきます！」と いいました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_17_l6",
    "text": "のこさず ピカピカに たべて、「ごちそうさまでした」と おれいを いいました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_17_v1",
    "text": "おべんとう",
    "lang": "ja"
  },
  {
    "key": "ja_story_17_v2",
    "text": "いただきます",
    "lang": "ja"
  },
  {
    "key": "ja_story_17_v3",
    "text": "えんそく",
    "lang": "ja"
  },
  {
    "key": "ja_story_17_q1",
    "text": "Món rau xanh nào trong hộp bento trông giống những cái cây nhỏ trong khu rừng?",
    "lang": "vi"
  },
  {
    "key": "ja_st17_q1_o1",
    "text": "Bông súp lơ xanh (ブロッコリー)",
    "lang": "vi"
  },
  {
    "key": "ja_st17_q1_o2",
    "text": "Miếng bánh pizza hải sản",
    "lang": "vi"
  },
  {
    "key": "ja_st17_q1_o3",
    "text": "Chiếc bánh vòng phủ đường",
    "lang": "vi"
  },
  {
    "key": "ja_st17_q1_o4",
    "text": "Cây kem tươi vị dâu tây",
    "lang": "vi"
  },
  {
    "key": "ja_story_17_q2",
    "text": "Trước khi mở đũa ăn hộp cơm bento, cậu bé và bạn bè cùng nói câu gì?",
    "lang": "vi"
  },
  {
    "key": "ja_st17_q2_o1",
    "text": "Itadakimasu! (Xin phép được dùng bữa!)",
    "lang": "vi"
  },
  {
    "key": "ja_st17_q2_o2",
    "text": "Oyasuminasai! (Chúc ngủ ngon!)",
    "lang": "vi"
  },
  {
    "key": "ja_st17_q2_o3",
    "text": "Sayounara! (Tạm biệt nhé!)",
    "lang": "vi"
  },
  {
    "key": "ja_st17_q2_o4",
    "text": "Ohayou! (Chào buổi sáng!)",
    "lang": "vi"
  },
  {
    "key": "ja_story_18",
    "text": "おじいさんの いえの やせた ねずみと、やまの ふとった ねずみが すもうを とりました。 「はっけよい、のこった！」いつも やせた ねずみが まけて しまいます。 かわいそうに おもった おじいさんと おばあさんは、おもちを やいて あげました。 おもちを たべた ねずみは、ちからが モリモリ わいて きました！ 「のこった、のこった！」つぎの 日は なんと いえの ねずみが かちました！ ふたりは おもちを なかよく たべて、こばんを おじいさんに おれいに わたしました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_18_l1",
    "text": "おじいさんの いえの やせた ねずみと、やまの ふとった ねずみが すもうを とりました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_18_l2",
    "text": "「はっけよい、のこった！」いつも やせた ねずみが まけて しまいます。",
    "lang": "ja"
  },
  {
    "key": "ja_story_18_l3",
    "text": "かわいそうに おもった おじいさんと おばあさんは、おもちを やいて あげました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_18_l4",
    "text": "おもちを たべた ねずみは、ちからが モリモリ わいて きました！",
    "lang": "ja"
  },
  {
    "key": "ja_story_18_l5",
    "text": "「のこった、のこった！」つぎの 日は なんと いえの ねずみが かちました！",
    "lang": "ja"
  },
  {
    "key": "ja_story_18_l6",
    "text": "ふたりは おもちを なかよく たべて、こばんを おじいさんに おれいに わたしました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_18_v1",
    "text": "すもう",
    "lang": "ja"
  },
  {
    "key": "ja_story_18_v2",
    "text": "ちから",
    "lang": "ja"
  },
  {
    "key": "ja_story_18_v3",
    "text": "はっけよい",
    "lang": "ja"
  },
  {
    "key": "ja_story_18_q1",
    "text": "Hai ông bà nghèo đã cho chú chuột nhà ăn món gì giúp chú khỏe mạnh lên?",
    "lang": "vi"
  },
  {
    "key": "ja_st18_q1_o1",
    "text": "Bánh giầy mochi nướng thơm ngon",
    "lang": "vi"
  },
  {
    "key": "ja_st18_q1_o2",
    "text": "Ly kem đá bào si-rô dâu",
    "lang": "vi"
  },
  {
    "key": "ja_st18_q1_o3",
    "text": "Nước ngọt có ga nhiều đá",
    "lang": "vi"
  },
  {
    "key": "ja_st18_q1_o4",
    "text": "Khoai tây chiên đóng gói",
    "lang": "vi"
  },
  {
    "key": "ja_story_18_q2",
    "text": "Sau trận đấu sumo, hai chú chuột đã làm gì cùng nhau?",
    "lang": "vi"
  },
  {
    "key": "ja_st18_q2_o1",
    "text": "Chia nhau ăn mochi hòa thuận và biếu ông bà tiền vàng",
    "lang": "vi"
  },
  {
    "key": "ja_st18_q2_o2",
    "text": "Giận dỗi không nhìn mặt nhau nữa",
    "lang": "vi"
  },
  {
    "key": "ja_st18_q2_o3",
    "text": "Lên tàu hỏa bỏ nhà đi thật xa",
    "lang": "vi"
  },
  {
    "key": "ja_st18_q2_o4",
    "text": "Ngồi xem tivi suốt cả ngày",
    "lang": "vi"
  },
  {
    "key": "ja_story_19",
    "text": "きれいな みどりいろの しんかんせん、「はやぶさ」が えきに きました。 先とうの かたちが とりのように ながくて、とても かっこいいです。 ながい はなが あるから、トンネルに はいっても おとが しずかです。 大きな 山や 青い 川を みながら、かぜのように はやく はしります。 はやぶさは たくさんの 人を のせて、きまった じかんに 正しく つきます。 ぼくも いつか はやぶさに のって、とおい まちへ いって みたいです。",
    "lang": "ja"
  },
  {
    "key": "ja_story_19_l1",
    "text": "きれいな みどりいろの しんかんせん、「はやぶさ」が えきに きました。",
    "lang": "ja"
  },
  {
    "key": "ja_story_19_l2",
    "text": "先とうの かたちが とりのように ながくて、とても かっこいいです。",
    "lang": "ja"
  },
  {
    "key": "ja_story_19_l3",
    "text": "ながい はなが あるから、トンネルに はいっても おとが しずかです。",
    "lang": "ja"
  },
  {
    "key": "ja_story_19_l4",
    "text": "大きな 山や 青い 川を みながら、かぜのように はやく はしります。",
    "lang": "ja"
  },
  {
    "key": "ja_story_19_l5",
    "text": "はやぶさは たくさんの 人を のせて、きまった じかんに 正しく つきます。",
    "lang": "ja"
  },
  {
    "key": "ja_story_19_l6",
    "text": "ぼくも いつか はやぶさに のって、とおい まちへ いって みたいです。",
    "lang": "ja"
  },
  {
    "key": "ja_story_19_v1",
    "text": "しんかんせん",
    "lang": "ja"
  },
  {
    "key": "ja_story_19_v2",
    "text": "みどりいろ",
    "lang": "ja"
  },
  {
    "key": "ja_story_19_v3",
    "text": "えき",
    "lang": "ja"
  },
  {
    "key": "ja_story_19_q1",
    "text": "Chiếc mũi thuôn dài của tàu siêu tốc Hayabusa có tác dụng thông minh gì?",
    "lang": "vi"
  },
  {
    "key": "ja_st19_q1_o1",
    "text": "Giúp tàu lao vào đường hầm êm ái, ít tiếng ồn",
    "lang": "vi"
  },
  {
    "key": "ja_st19_q1_o2",
    "text": "Giúp tàu biến thành tàu ngầm lặn dưới biển",
    "lang": "vi"
  },
  {
    "key": "ja_st19_q1_o3",
    "text": "Dùng để treo bóng bay nhiều màu sắc",
    "lang": "vi"
  },
  {
    "key": "ja_st19_q1_o4",
    "text": "Dùng để đựng bỏng ngô cho hành khách",
    "lang": "vi"
  },
  {
    "key": "ja_story_19_q2",
    "text": "Tàu siêu tốc Hayabusa nổi bật với màu sắc chủ đạo nào?",
    "lang": "vi"
  },
  {
    "key": "ja_st19_q2_o1",
    "text": "Màu xanh ngọc (みどりいろ) kết hợp thân trắng",
    "lang": "vi"
  },
  {
    "key": "ja_st19_q2_o2",
    "text": "Toàn bộ thân tàu sơn màu tím đậm",
    "lang": "vi"
  },
  {
    "key": "ja_st19_q2_o3",
    "text": "Màu nâu gỗ giống cổ tích ngày xưa",
    "lang": "vi"
  },
  {
    "key": "ja_st19_q2_o4",
    "text": "Màu đen tuyền từ đầu đến đuôi",
    "lang": "vi"
  },
  {
    "key": "ja_story_20",
    "text": "はるになると、くさの 中に きいろい たんぽぽの 花が さきます。 二日 三日 たつと、その 花は しぼんで くろっぽく なります。 すると くきが じめんに ぐったり たおれて、たねに えいようを おくります。 やがて しろい わたげが できると、くきは ぐんぐん 上へ 立ちあがります。 そして、はるの かぜが ふくと、わたげの たねは とおくへ とんで いきます。 おちた ばしょで ねを だして、つぎの はるに また きれいな 花を さかせます。",
    "lang": "ja"
  },
  {
    "key": "ja_story_20_l1",
    "text": "はるになると、くさの 中に きいろい たんぽぽの 花が さきます。",
    "lang": "ja"
  },
  {
    "key": "ja_story_20_l2",
    "text": "二日 三日 たつと、その 花は しぼんで くろっぽく なります。",
    "lang": "ja"
  },
  {
    "key": "ja_story_20_l3",
    "text": "すると くきが じめんに ぐったり たおれて、たねに えいようを おくります。",
    "lang": "ja"
  },
  {
    "key": "ja_story_20_l4",
    "text": "やがて しろい わたげが できると、くきは ぐんぐん 上へ 立ちあがります。",
    "lang": "ja"
  },
  {
    "key": "ja_story_20_l5",
    "text": "そして、はるの かぜが ふくと、わたげの たねは とおくへ とんで いきます。",
    "lang": "ja"
  },
  {
    "key": "ja_story_20_l6",
    "text": "おちた ばしょで ねを だして、つぎの はるに また きれいな 花を さかせます。",
    "lang": "ja"
  },
  {
    "key": "ja_story_20_v1",
    "text": "たんぽぽ",
    "lang": "ja"
  },
  {
    "key": "ja_story_20_v2",
    "text": "わたげ",
    "lang": "ja"
  },
  {
    "key": "ja_story_20_v3",
    "text": "かぜ",
    "lang": "ja"
  },
  {
    "key": "ja_story_20_q1",
    "text": "Sau khi hoa bồ công anh khép lại, vì sao thân cây lại nằm rạp sát xuống mặt đất?",
    "lang": "vi"
  },
  {
    "key": "ja_st20_q1_o1",
    "text": "Để nghỉ ngơi và dồn chất dinh dưỡng nuôi hạt lớn khỏe",
    "lang": "vi"
  },
  {
    "key": "ja_st20_q1_o2",
    "text": "Vì hoa bị ốm không còn lớn lên được nữa",
    "lang": "vi"
  },
  {
    "key": "ja_st20_q1_o3",
    "text": "Để trốn không cho đàn kiến nhìn thấy",
    "lang": "vi"
  },
  {
    "key": "ja_st20_q1_o4",
    "text": "Vì trời mưa làm gãy mất thân cây",
    "lang": "vi"
  },
  {
    "key": "ja_story_20_q2",
    "text": "Khi dù lông trắng đã sẵn sàng, nhờ đâu hạt bồ công anh bay đến những vùng đất mới?",
    "lang": "vi"
  },
  {
    "key": "ja_st20_q2_o1",
    "text": "Nhờ làn gió xuân thổi mang dù lông bay đi xa",
    "lang": "vi"
  },
  {
    "key": "ja_st20_q2_o2",
    "text": "Nhờ xe cứu hỏa chở đi gieo trồng",
    "lang": "vi"
  },
  {
    "key": "ja_st20_q2_o3",
    "text": "Nhờ bạn ếch xanh cõng trên lưng",
    "lang": "vi"
  },
  {
    "key": "ja_st20_q2_o4",
    "text": "Nhờ tên lửa phóng vào vũ trụ",
    "lang": "vi"
  }
]

# Regenerate every modified ja_story_1..10 line/question whose text changed
FORCE_REGEN_KEYS = set()  # JA 421/421 already generated; pass --force to regenerate all



def sha256_file(path: pathlib.Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def clean_vi_tts(text: str) -> str:
    s = text.replace("→", ", ").replace("—", ", ").replace("-", " ")
    s = " ".join(s.split()).strip()
    if s and not s.endswith((".", "!", "?")):
        s += "."
    return s


async def try_one(job, sem):
    path, text, voice, rate, allow_period_swap = job
    tmp = path.with_suffix(".mp3.tmp")
    async with sem:
        try:
            conn = aiohttp.TCPConnector(resolver=aiohttp.ThreadedResolver())
            await edge_tts.Communicate(
                text, voice, rate=rate, connector=conn, connect_timeout=8, receive_timeout=12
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

    # Build individual file jobs so F and M are completely independent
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
        f_force = force or (key in FORCE_REGEN_KEYS)
        if f_force or not (fpath.exists() and fpath.stat().st_size >= 500):
            jobs.append([fpath, text, f_voice, f_rate, lang == "vi"])
        if f_force or not (mpath.exists() and mpath.stat().st_size >= 500) or (
            fpath.exists() and mpath.exists() and sha256_file(fpath) == sha256_file(mpath)
        ):
            jobs.append([mpath, text, m_voice, m_rate, lang == "vi"])

    print(f"Pending individual voice files: {len(jobs)}", flush=True)
    if not jobs:
        print("All files already present and distinct!")
        return

    sem = asyncio.Semaphore(4)
    zero_waves = 0
    for wave in range(1, 35):
        if not jobs:
            break
        # Swap trailing '?' -> '.' after wave 2 on any stubborn VI question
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
            await asyncio.sleep(1.5)

    if jobs:
        raise RuntimeError(f"Still missing after 34 waves ({len(jobs)}): {[j[0].name for j in jobs[:10]]}")

    # Final F != M SHA-256 sanity verification across all ITEMS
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
