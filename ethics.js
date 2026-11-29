// ========================================================
// BỘ MÔN ĐẠO ĐỨC & HĐTN LỚP 1 (CT GDPT 2018 • KNTT 2026 & TT 17/2025) + MEXT 道徳
// Gồm 4 phần: 13 Bài học thói quen đẹp (gồm Công dân số & 20-20-20), 13 Tình huống nhập vai (8 câu/lượt),
// Game Nên/Không Nên (18 câu, 10 câu/lượt), Đèn Giao Thông & Phân Loại Rác (10 món, 8 món/lượt)
// ========================================================

const ETHICS_LESSONS_DATA = [
  {
    id: 'eth_1',
    image: 'images/ethics/eth_1.jpg',
    badge: '🏠 GIA ĐÌNH',
    title: 'Yêu thương & Hiếu thảo với Ba Mẹ, Ông Bà',
    icon: '👨‍👩‍👦',
    ja: 'おやこうこう・かぞく (Gia đình & Hiếu thảo)',
    summary: 'Lễ phép thưa gửi, nói lời yêu thương và phụ giúp ba mẹ việc nhỏ vừa sức.',
    practice: 'Hàng ngày: Dọn đồ chơi, rót nước mời ba mẹ, gọi điện hỏi thăm ông bà.',
    audioKey: 'ethics_lesson_1'
  },
  {
    id: 'eth_2',
    image: 'images/ethics/eth_2.jpg',
    badge: '🙇 LỄ PHÉP',
    title: 'Chào hỏi, Cảm ơn & Xin lỗi đúng lúc',
    icon: '🙏',
    ja: 'あいさつ・ありがとう・ごめんなさい',
    summary: 'Khoanh tay chào người lớn, nhận bằng hai tay nói "Con cảm ơn ạ!" và biết nhận lỗi "Con xin lỗi ạ!".',
    practice: 'Gặp người lớn luôn mỉm cười chào hỏi rõ ràng.',
    audioKey: 'ethics_lesson_2'
  },
  {
    id: 'eth_3',
    image: 'images/ethics/eth_3.jpg',
    badge: '🪥 TỰ LẬP',
    title: 'Tự giác giữ vệ sinh & Tự soạn đồ dùng',
    icon: '🧼',
    ja: 'てあらい・はみがき・じりつ',
    summary: 'Đánh răng sáng tối, rửa tay xà phòng trước khi ăn, tự gấp quần áo và soạn cặp đi học.',
    practice: 'Bé 6 tuổi tự lập làm việc cá nhân không cần ba mẹ nhắc nhiều.',
    audioKey: 'ethics_lesson_3'
  },
  {
    id: 'eth_4',
    image: 'images/ethics/eth_4.svg',
    badge: '🌟 TRUNG THỰC',
    title: 'Thật thà, dũng cảm nhận lỗi & trả đồ nhặt được',
    icon: '💎',
    ja: 'しょうじき (Chân thật)',
    summary: 'Không nói dối bao che lỗi; lỡ làm sai thì dũng cảm nhận lỗi; nhặt được của rơi tìm trả lại.',
    practice: 'Trung thực giúp mọi người luôn tin tưởng và yêu quý Bảo Long.',
    audioKey: 'ethics_lesson_4'
  },
  {
    id: 'eth_5',
    image: 'images/ethics/eth_5.svg',
    badge: '🤝 TÌNH BẠN',
    title: 'Hòa đồng, chia sẻ & Biết xếp hàng chờ tới lượt',
    icon: '🧑‍🤝‍🧑',
    ja: 'なかよし・じゅんばん (Xếp hàng)',
    summary: 'Biết nhường nhịn em nhỏ, chia sẻ đồ chơi với bạn, luôn xếp hàng trật tự không chen lấn.',
    practice: 'Chơi vui cùng bạn bè ở trường, không trêu chọc hay đánh bạn.',
    audioKey: 'ethics_lesson_5'
  },
  {
    id: 'eth_6',
    image: 'images/ethics/eth_6.svg',
    badge: '🚦 AN TOÀN',
    title: 'Tuân thủ luật giao thông & Trật tự công cộng',
    icon: '🚸',
    ja: 'こうつうあんぜん・マナー',
    summary: 'Đèn đỏ dừng lại, đèn xanh mới đi; thắt dây an toàn trên ô tô; giữ im lặng văn minh trên tàu Shinkansen.',
    practice: 'Quan sát hai bên khi qua đường vạch kẻ trắng và luôn nắm tay ba mẹ.',
    audioKey: 'ethics_lesson_6'
  },
  {
    id: 'eth_7',
    image: 'images/ethics/eth_7.jpg',
    badge: '🌍 CÔNG DÂN XANH',
    title: 'Bảo vệ thiên nhiên & Phân loại rác sạch đẹp',
    icon: '♻️',
    ja: 'エコ・ゴミぶんべつ (Phân loại rác)',
    summary: 'Không vứt rác bừa bãi, biết phân loại chai nhựa / rác hữu cơ / pin, tắt nước điện khi không dùng.',
    practice: 'Yêu cây xanh, không bẻ cành hái hoa nơi công viên.',
    audioKey: 'ethics_lesson_7'
  },
  {
    id: 'eth_8',
    image: 'images/ethics/eth_8.jpg',
    badge: '🇻🇳 NGUỒN CỘI',
    title: 'Chăm chỉ học tập & Tự hào gốc Việt Nam',
    icon: '📚',
    ja: 'べんきょう・ベトナムの心',
    summary: 'Chăm học tiếng Việt và Toán lớp 1 để đọc sách, nói chuyện thân thương với gia đình hai quê hương Việt - Nhật.',
    practice: 'Hoàn thành bài học mỗi ngày trước khi xem tivi hay chơi game.',
    audioKey: 'ethics_lesson_8'
  },
  {
    id: 'eth_9',
    image: 'images/ethics/eth_9.svg',
    badge: '⏱️ ĐÚNG GIỜ',
    title: 'Đi ngủ đúng giờ & Giữ lời hứa (HĐTN Lớp 1)',
    icon: '⏰',
    ja: 'やくそく・じかんをまもる',
    summary: 'Đã hứa với ba mẹ, thầy cô hay bạn bè thì cố gắng làm đúng hẹn, không để người khác chờ lâu.',
    practice: '9 giờ tối đánh răng lên giường ngủ đúng giờ để sáng dậy khỏe mạnh!',
    audioKey: 'ethics_lesson_9'
  },
  {
    id: 'eth_10',
    image: 'images/ethics/eth_10.svg',
    badge: '🛡️ AN TOÀN',
    title: 'Phòng tránh nguy hiểm & Tự bảo vệ bản thân',
    icon: '🆘',
    ja: 'あんぜん・じぶんをまもる',
    summary: 'Không chạm tay ướt vào ổ điện, không tự nghịch dao kéo nước nóng, không đi theo người lạ mặt.',
    practice: 'Thuộc số điện thoại của ba mẹ và biết gọi người lớn giúp đỡ khi cần.',
    audioKey: 'ethics_lesson_10'
  },
  {
    id: 'eth_11',
    image: 'images/ethics/eth_11.svg',
    badge: '🎒 TỰ PHỤC VỤ',
    title: 'Tự chuẩn bị cặp sách & Giữ gìn đồ dùng (ランドセル)',
    icon: '🎒',
    ja: 'じぶんのことはじぶんで',
    summary: 'Buổi tối tự kiểm tra sách vở, bút chì, hộp màu cho gọn vào cặp sách trước khi đi ngủ.',
    practice: 'Chuẩn bị xong xuôi cặp sách từ tối hôm trước.',
    audioKey: 'ethics_lesson_11'
  },
  {
    id: 'eth_12',
    image: 'images/ethics/eth_12.svg',
    badge: '🍚 TIẾT KIỆM',
    title: 'Quý trọng thức ăn & Tiết kiệm điện nước',
    icon: '🍙',
    ja: 'もったいない・かんしゃ',
    summary: 'Ăn hết cơm trong bát không bỏ thừa, luôn nói Itadakimasu / Con mời ba mẹ và khóa vòi nước sau khi dùng.',
    practice: 'Lấy lượng cơm thức ăn vừa đủ ăn hết sạch sẽ mỗi bữa.',
    audioKey: 'ethics_lesson_12'
  },
  {
    id: 'eth_13',
    image: 'images/ethics/eth_10.svg',
    badge: '💻 CÔNG DÂN SỐ 2026',
    title: 'An toàn trên mạng & Quy tắc 20-20-20 bảo vệ mắt',
    icon: '📱',
    ja: 'デジタルあんぜん・めをまもる',
    summary: 'Chỉ xem màn hình khi ba mẹ cho phép, không bấm vào bảng quảng cáo lạ và nhớ nhìn xa 20 giây sau mỗi 20 phút.',
    practice: 'Mỗi 20 phút học trên màn hình, nhìn ra cây xanh ngoài cửa sổ 20 giây!',
    audioKey: 'ethics_lesson_13'
  }
];

const ETHICS_SITUATIONS_DATA = [
  {
    id: 'sit1',
    image: 'images/ethics/eth_5.svg',
    badge: '🛝 Xếp hàng nơi công cộng',
    audioKey: 'ethics_sit_1',
    icon: '🎡',
    question: 'Ở công viên, nhiều bạn đang xếp hàng chờ tới lượt chơi cầu trượt. Bảo Long muốn chơi nhanh thì làm sao?',
    options: [
      { text: 'Xếp hàng ngay ngắn phía sau và chờ tới lượt của mình', isGood: true, feedback: 'Chuẩn công dân văn minh! Xếp hàng giúp mọi người chơi vui và an toàn!' },
      { text: 'Chen lên phía trước đẩy các bạn ra để chơi trước', isGood: false, feedback: 'Chen lấn có thể làm bạn bị ngã đau đấy, Bảo Long đứng xếp hàng nhé!' }
    ]
  },
  {
    id: 'sit2',
    image: 'images/ethics/sit_shinkansen.svg',
    badge: '🚅 Văn minh trên Tàu Shinkansen',
    audioKey: 'ethics_sit_2',
    icon: '🚅',
    question: 'Khi đang đi trên tàu điện Shinkansen hoặc xe buýt đông người cùng ba mẹ, Bảo Long nên làm gì?',
    options: [
      { text: 'Nói chuyện nhỏ nhẹ, ngồi yên trên ghế để mọi người nghỉ ngơi', isGood: true, feedback: 'Tuyệt vời! Ở Nhật hay Việt Nam thì giữ trật tự trên tàu đều rất lịch sự!' },
      { text: 'La hét thật to và chạy nhảy dọc hành lang tàu', isGood: false, feedback: 'Ồn ào và chạy trên tàu rất dễ ngã và làm phiền mọi người xung quanh đó!' }
    ]
  },
  {
    id: 'sit3',
    image: 'images/ethics/sit_spill_water.svg',
    badge: '🌟 Dũng cảm nhận lỗi',
    audioKey: 'ethics_sit_3',
    icon: '🥛',
    question: 'Khi tự rót nước, Bảo Long lỡ tay làm đổ hết nước ra bàn ăn. Con sẽ làm gì ngay lúc đó?',
    options: [
      { text: 'Nói thật "Con xin lỗi mẹ, con lỡ tay!" rồi lấy khăn lau sạch', isGood: true, feedback: 'Hoan hô dũng khí nhận lỗi! Sai biết sửa mới là cậu bé thật thà đáng khen!' },
      { text: 'Chạy đi trốn hoặc đổ lỗi tại chú mèo làm đổ', isGood: false, feedback: 'Nói dối hay đổ thừa sẽ làm ba mẹ buồn, dũng cảm nhận lỗi tốt hơn nhiều nhé!' }
    ]
  },
  {
    id: 'sit4',
    image: 'images/ethics/eth_2.jpg',
    badge: '🎁 Lễ phép khi nhận quà',
    audioKey: 'ethics_sit_4',
    icon: '🎁',
    question: 'Ông bà ở Việt Nam gửi tặng Bảo Long một hộp đồ chơi khủng long mới. Khi nhận quà từ người lớn, con làm gì?',
    options: [
      { text: 'Đưa cả hai tay nhận quà, cúi chào và nói to "Con cảm ơn ông bà ạ!"', isGood: true, feedback: 'Quá lễ phép! Ông bà nghe được chắc chắn sẽ mỉm cười hạnh phúc lắm!' },
      { text: 'Cầm lấy bằng một tay rồi chạy đi chơi chẳng nói lời nào', isGood: false, feedback: 'Đón bằng hai tay và nói "Con cảm ơn ạ" mới là bé ngoan lễ phép Bảo Long nhé!' }
    ]
  },
  {
    id: 'sit5',
    image: 'images/ethics/eth_6.svg',
    badge: '🚦 An toàn qua đường',
    audioKey: 'ethics_sit_5',
    icon: '🚦',
    question: 'Tới ngã tư đường phố, đèn tín hiệu cho người đi bộ đang sáng màu ĐỎ 🔴 nhưng đường vắng xe. Con làm thế nào?',
    options: [
      { text: 'Đứng yên trên vỉa hè chờ đèn chuyển sang XANH 🟢 rồi nắm tay ba bước qua', isGood: true, feedback: 'An toàn là số 1! Tuyệt đối dừng lại khi có đèn đỏ kể cả khi đường vắng!' },
      { text: 'Chạy ù qua đường một mình thật nhanh trước khi xe tới', isGood: false, feedback: 'Ôi nguy hiểm quá! Phải chờ đèn xanh và quan sát xe kỹ mới qua đường nhé!' }
    ]
  },
  {
    id: 'sit6',
    image: 'images/science/sc_topic_1.jpg',
    badge: '🧸 Tự lập thu dọn đồ chơi',
    audioKey: 'ethics_sit_6',
    icon: '🦖',
    question: 'Bảo Long vừa bày 10 chú khủng long và xe cứu hỏa chơi khắp phòng, giờ mẹ gọi vào ăn cơm tối. Con làm gì?',
    options: [
      { text: 'Nhanh nhẹn cất gọn khủng long và xe vào hộp đồ chơi rồi đi rửa tay ăn cơm', isGood: true, feedback: 'Bé Bảo Long tự lập quá! Nhà gọn gàng sạch đẹp lại đỡ vất vả cho mẹ!' },
      { text: 'Bỏ mặc đồ chơi vương vãi trên sàn để mẹ đi làm về phải dọn', isGood: false, feedback: 'Đồ chơi mình bày ra mình tự cất gọn mới là người lớn tự giác 6 tuổi nhé!' }
    ]
  },
  {
    id: 'sit7',
    image: 'images/ethics/sit_help_friend.svg',
    badge: '🤕 Yêu thương bạn bè',
    audioKey: 'ethics_sit_7',
    icon: '🩹',
    question: 'Trong giờ ra chơi ở sân trường, một bạn cùng lớp chẳng may chạy bị vấp ngã đau chân. Bảo Long sẽ làm gì?',
    options: [
      { text: 'Chạy lại hỏi thăm "Bạn có sao không?", đỡ bạn dậy và gọi cô giáo giúp', isGood: true, feedback: 'Trái tim nhân hậu quá! Giúp bạn lúc khó khăn là điều tuyệt vời nhất!' },
      { text: 'Chỉ tay cười bạn ngã rồi bỏ đi chơi trò khác', isGood: false, feedback: 'Thấy bạn bị đau chúng mình cần thương và giúp đỡ, không được cười nhạo bạn!' }
    ]
  },
  {
    id: 'sit8',
    image: 'images/ethics/eth_7.jpg',
    badge: '♻️ Giữ gìn môi trường sạch đẹp',
    audioKey: 'ethics_sit_8',
    icon: '🧃',
    question: 'Đi dạo công viên uống xong hộp sữa mà ngay chỗ ngồi chưa thấy thùng rác, Bảo Long nên làm gì với vỏ hộp?',
    options: [
      { text: 'Cầm theo hoặc bỏ vào túi ba lô, tìm đúng thùng rác để phân loại bỏ vào', isGood: true, feedback: 'Đúng chuẩn công dân xanh yêu thiên nhiên rồi Bảo Long ơi!' },
      { text: 'Ném đại hộp sữa vào bụi cây công viên để đỡ mỏi tay', isGood: false, feedback: 'Vứt rác bừa bãi làm bẩn công viên và hại các chú chim đấy, giữ tìm thùng rác nhé!' }
    ]
  },
  {
    id: 'sit9',
    image: 'images/ethics/sit_stranger_gate.svg',
    badge: '🆘 An toàn với người lạ',
    audioKey: 'ethics_sit_9',
    icon: '🚪',
    question: 'Ở cổng trường có người lạ mặt đưa kẹo ngon rủ Bảo Long đi theo ra chỗ khác chơi, con làm gì?',
    options: [
      { text: 'Lắc đầu từ chối ngay, chạy vào gặp cô giáo hoặc chú bảo vệ trường', isGood: true, feedback: 'Cực kỳ cảnh giác và thông minh! Tuyệt đối không theo người lạ!' },
      { text: 'Nhận kẹo rồi đi theo xem có đồ chơi gì vui không', isGood: false, feedback: 'Nguy hiểm lắm Bảo Long ơi! Không nhận quà hay đi theo người lạ mặt nhé!' }
    ]
  },
  {
    id: 'sit10',
    image: 'images/ethics/eth_11.svg',
    badge: '🎒 Tự chuẩn bị đi học',
    audioKey: 'ethics_sit_10',
    icon: '🎒',
    question: 'Tối nay ăn cơm và học bài xong rồi, ngày mai đi học lớp 1 thì tối nay Bảo Long nên làm gì?',
    options: [
      { text: 'Tự xếp sách vở, hộp bút gọn vào cặp sách rồi đi ngủ sớm lúc 9 giờ', isGood: true, feedback: 'Hoan hô tính tự lập! Sáng mai sẽ không bị quên đồ dùng nữa!' },
      { text: 'Chơi điện tử khuya muộn rồi sáng mai để mẹ soạn cặp giúp', isGood: false, feedback: 'Học sinh lớp 1 tự soạn cặp từ tối và ngủ sớm mới khỏe mạnh và giỏi giang!' }
    ]
  },
  {
    id: 'sit11',
    image: 'images/ethics/eth_10.svg',
    badge: '⚡ An toàn điện nước ở nhà',
    audioKey: 'ethics_sit_11',
    icon: '🔌',
    question: 'Vừa rửa tay xong còn ướt sũng nước, Bảo Long muốn bật quạt điện trong phòng. Con làm sao cho an toàn?',
    options: [
      { text: 'Lau tay thật khô bằng khăn sạch rồi mới bấm công tắc hoặc nhờ ba mẹ bật', isGood: true, feedback: 'Rất an toàn! Tay ướt chạm ổ điện cực kỳ nguy hiểm đấy!' },
      { text: 'Để nguyên tay ướt ròng ròng cắm thẳng phích điện vào ổ tường', isGood: false, feedback: 'Nước dẫn điện rất nguy hiểm! Phải lau thật khô tay mới chạm công tắc nhé!' }
    ]
  },
  {
    id: 'sit12',
    image: 'images/ethics/eth_4.svg',
    badge: '💎 Trả lại đồ nhặt được',
    audioKey: 'ethics_sit_12',
    icon: '👛',
    question: 'Trong sân trường Bảo Long nhặt được một cục tẩy hình khủng long rất đẹp mà bạn nào làm rơi. Con làm gì?',
    options: [
      { text: 'Đưa cho cô giáo chủ nhiệm để tìm trả lại cho bạn bị mất', isGood: true, feedback: 'Trái tim thật thà trung thực quá! Bạn mất đồ chắc sẽ vui lắm!' },
      { text: 'Giấu nhanh vào túi quần mang về nhà làm của riêng mình', isGood: false, feedback: 'Nhặt được của rơi trả lại người mất mới là bé ngoan trung thực nhé!' }
    ]
  },
  {
    id: 'sit13',
    image: 'images/ethics/eth_10.svg',
    badge: '📱 An toàn không gian số 2026',
    audioKey: 'ethics_sit_13',
    icon: '💻',
    question: 'Đang học trên máy tính bảng thì hiện ra bảng lạ bảo bấm vào để nhận quà miễn phí. Bảo Long làm gì?',
    options: [
      { text: 'Không tự bấm vào bảng lạ mà gọi ba mẹ kiểm tra giúp ngay', isGood: true, feedback: 'Chuẩn công dân số nhí! Không bấm link lạ giúp bảo vệ máy và gia đình an toàn!' },
      { text: 'Tò mò bấm ngay vào nút nhận quà nhấp nháy', isGood: false, feedback: 'Cẩn thận nhé! Bảng lạ có thể không an toàn, hãy luôn hỏi ba mẹ trước!' }
    ]
  }
];

const ETHICS_TF_DATA = [
  { id: 'tf1', icon: '🪥', text: 'Tự giác đánh răng buổi sáng và trước khi đi ngủ', shouldDo: true, reason: 'Bảo vệ hàm răng trắng khỏe không bị sâu răng!', audioKey: 'ethics_tf_1' },
  { id: 'tf2', icon: '📢', text: 'Hét ầm ĩ khi đang ở trong thư viện hoặc bệnh viện', shouldDo: false, reason: 'Thư viện và bệnh viện cần sự yên tĩnh cho mọi người.', audioKey: 'ethics_tf_2' },
  { id: 'tf3', icon: '🙏', text: 'Nói "Con cảm ơn ạ" khi được người khác giúp đỡ', shouldDo: true, reason: 'Lời cảm ơn là phép lịch sự kỳ diệu khiến ai cũng vui!', audioKey: 'ethics_tf_3' },
  { id: 'tf4', icon: '🌺', text: 'Hái trộm hoa và giẫm lên thảm cỏ trong công viên', shouldDo: false, reason: 'Cần giữ gìn hoa cỏ đẹp để mọi người cùng ngắm.', audioKey: 'ethics_tf_4' },
  { id: 'tf5', icon: '🤲', text: 'Đưa và nhận đồ với ông bà, ba mẹ bằng cả hai tay', shouldDo: true, reason: 'Đưa bằng hai tay thể hiện sự kính trọng và ngoan ngoãn.', audioKey: 'ethics_tf_5' },
  { id: 'tf6', icon: '🤥', text: 'Nói dối ba mẹ để trốn làm bài tập về nhà', shouldDo: false, reason: 'Trẻ ngoan luôn thật thà, chăm chỉ hoàn thành bài tập trước khi chơi.', audioKey: 'ethics_tf_6' },
  { id: 'tf7', icon: '🧼', text: 'Rửa tay sạch bằng xà phòng trước khi ăn cơm', shouldDo: true, reason: 'Rửa tay diệt vi khuẩn giúp Bảo Long bụng khỏe mạnh!', audioKey: 'ethics_tf_7' },
  { id: 'tf8', icon: '🚌', text: 'Xô đẩy chen lấn khi bước lên xe buýt đông người', shouldDo: false, reason: 'Xếp hàng nhường người già và lên từng người mới an toàn.', audioKey: 'ethics_tf_8' },
  { id: 'tf9', icon: '💡', text: 'Tắt đèn và khóa vòi nước cẩn thận sau khi sử dụng', shouldDo: true, reason: 'Tiết kiệm điện nước giúp bảo vệ tài nguyên Trái Đất!', audioKey: 'ethics_tf_9' },
  { id: 'tf10', icon: '🗑️', text: 'Ném rác bừa bãi ra đường phố khi không ai nhìn thấy', shouldDo: false, reason: 'Giữ đường phố sạch đẹp là trách nhiệm của mỗi công dân nhí!', audioKey: 'ethics_tf_10' },
  { id: 'tf11', icon: '🎒', text: 'Tự gấp quần áo và soạn sách vở vào cặp trước khi ngủ', shouldDo: true, reason: 'Tập tính tự lập gọn gàng chuẩn học sinh lớp 1!', audioKey: 'ethics_tf_11' },
  { id: 'tf12', icon: '🏃', text: 'Chạy giỡn xô đẩy bạn trên cầu thang trường học', shouldDo: false, reason: 'Đi chậm bám tay vịn cầu thang mới không bị trượt ngã!', audioKey: 'ethics_tf_12' },
  { id: 'tf13', icon: '🍚', text: 'Ăn hết thức ăn trong bát và không kén chọn bỏ mứa', shouldDo: true, reason: 'Quý trọng công sức của ba mẹ và bác nông dân!', audioKey: 'ethics_tf_13' },
  { id: 'tf14', icon: '🔌', text: 'Cầm kéo sắt hoặc que chọc vào lỗ ổ cắm điện', shouldDo: false, reason: 'Vô cùng nguy hiểm! Tuyệt đối không nghịch ổ điện!', audioKey: 'ethics_tf_14' },
  { id: 'tf15', icon: '👂', text: 'Giơ tay xin phép cô giáo rồi mới phát biểu trong lớp', shouldDo: true, reason: 'Giữ nề nếp trật tự lắng nghe khi cô và bạn nói.', audioKey: 'ethics_tf_15' },
  { id: 'tf16', icon: '🐕', text: 'Chọc phá kéo đuôi con chó hoặc con mèo lạ ngoài đường', shouldDo: false, reason: 'Con vật hoảng sợ có thể cắn gây thương tích nguy hiểm!', audioKey: 'ethics_tf_16' },
  { id: 'tf17', icon: '👀', text: 'Thực hành quy tắc 20-20-20: xem màn hình 20 phút thì nghỉ nhìn xa bảo vệ mắt', shouldDo: true, reason: 'Giúp đôi mắt Bảo Long luôn sáng khỏe không bị mỏi hay cận thị!', audioKey: 'ethics_tf_17' },
  { id: 'tf18', icon: '📱', text: 'Tự ý bấm vào quảng cáo lạ hoặc nhắn tin cho người chưa quen trên mạng', shouldDo: false, reason: 'Bé lớp 1 luôn cần ba mẹ hướng dẫn khi dùng thiết bị kết nối mạng!', audioKey: 'ethics_tf_18' }
];

const ECO_TRASH_ITEMS = [
  { id: 'eco1', emoji: '🍌', name: 'Vỏ chuối chín', bin: 'organic', binName: 'Rác Hữu Cơ / Đốt được (Xanh lá)' },
  { id: 'eco2', emoji: '🧴', name: 'Chai nhựa PET', bin: 'recycle', binName: 'Rác Tái Chế (Vàng - Chai/Giấy/Lon)' },
  { id: 'eco3', emoji: '🔋', name: 'Cục pin đã hết', bin: 'hazard', binName: 'Pin & Rác Đặc Biệt (Đỏ)' },
  { id: 'eco4', emoji: '📰', name: 'Tờ báo giấy cũ', bin: 'recycle', binName: 'Rác Tái Chế (Vàng - Chai/Giấy/Lon)' },
  { id: 'eco5', emoji: '🍏', name: 'Lõi quả táo thừa', bin: 'organic', binName: 'Rác Hữu Cơ / Đốt được (Xanh lá)' },
  { id: 'eco6', emoji: '🥫', name: 'Vỏ lon nước ngọt', bin: 'recycle', binName: 'Rác Tái Chế (Vàng - Chai/Giấy/Lon)' },
  { id: 'eco7', emoji: '🍂', name: 'Lá cây rụng khô', bin: 'organic', binName: 'Rác Hữu Cơ / Đốt được (Xanh lá)' },
  { id: 'eco8', emoji: '💡', name: 'Bóng đèn hỏng', bin: 'hazard', binName: 'Pin & Rác Đặc Biệt (Đỏ)' },
  { id: 'eco9', emoji: '📦', name: 'Thùng giấy các-tông', bin: 'recycle', binName: 'Rác Tái Chế (Vàng - Chai/Giấy/Lon)' },
  { id: 'eco10', emoji: '🍉', name: 'Vỏ dưa hấu ăn xong', bin: 'organic', binName: 'Rác Hữu Cơ / Đốt được (Xanh lá)' }
];

// State Đạo Đức & GDCD
let currentEthicsTab = 'lessons'; // 'lessons' | 'situations' | 'truefalse' | 'traffic_eco'
let ethicsSessionScore = 0;
let ethicsAutoTimer = null;
let ethicsAutoRunning = false;
let ethicsEpoch = 0;

// Situations state
let ethicsSitQuestions = [];
let ethicsSitIndex = 0;
let ethicsSitScore = 0;

// True/False state
let ethicsTfQuestions = [];
let ethicsTfIndex = 0;
let ethicsTfScore = 0;
let ethicsTfStreak = 0;

// Eco trash game state
let ecoQueue = [];
let ecoIndex = 0;
let ecoScore = 0;

function addEthicsScore(pts) {
  ethicsSessionScore += pts;
  const el = document.getElementById('ethicsSessionStars');
  if (el) el.innerText = `⭐ Điểm Bé Ngoan: ${ethicsSessionScore}`;
}

function renderEthicsHub() {
  const el = document.getElementById('ethicsSessionStars');
  if (el) el.innerText = `⭐ Điểm Bé Ngoan: ${ethicsSessionScore}`;
  const lessonCount = ETHICS_LESSONS_DATA.length;
  const tabLbl = document.getElementById('ethicsTabLessonsLabel');
  if (tabLbl) tabLbl.innerText = `${lessonCount} Thói Quen Đẹp`;
  const headingEl = document.getElementById('ethicsLessonsHeading');
  if (headingEl) headingEl.innerText = `${lessonCount} Bài Học Bé Ngoan Lớp 1 (Chạm thẻ để nghe!)`;
  const retBtn = document.getElementById('ethicsReturnLessonsBtn');
  if (retBtn) retBtn.innerText = `💝 Xem lại ${lessonCount} Bài học`;
  switchEthicsSubTab(currentEthicsTab);
}

function stopEthicsAutoPlay() {
  ethicsAutoRunning = false;
  if (ethicsAutoTimer) {
    clearTimeout(ethicsAutoTimer);
    ethicsAutoTimer = null;
  }
  const btn = document.getElementById('btnAutoPlayEthics');
  if (btn) {
    btn.classList.remove('playing');
    btn.innerHTML = `<span>🎧</span> Nghe cả ${ETHICS_LESSONS_DATA.length} bài`;
  }
  document.querySelectorAll('#ethicsLessonsGrid .ethics-lesson-card.is-speaking-active').forEach(c => c.classList.remove('is-speaking-active'));
}

function switchEthicsSubTab(subtab) {
  stopEthicsAutoPlay();
  window.soundMgr?.stopAll?.();
  ethicsEpoch++;
  currentEthicsTab = subtab;

  const tabs = {
    lessons: ['ethicsPaneLessons', 'ethicsTabLessons'],
    situations: ['ethicsPaneSituations', 'ethicsTabSituations'],
    truefalse: ['ethicsPaneTrueFalse', 'ethicsTabTrueFalse'],
    traffic_eco: ['ethicsPaneTrafficEco', 'ethicsTabTrafficEco']
  };

  Object.entries(tabs).forEach(([k, [paneId, btnId]]) => {
    const p = document.getElementById(paneId);
    const b = document.getElementById(btnId);
    if (p) p.style.display = k === subtab ? 'block' : 'none';
    if (b) b.classList.toggle('active', k === subtab);
  });

  if (subtab === 'lessons') renderEthicsLessonsTab();
  else if (subtab === 'situations') initEthicsSituationsGame();
  else if (subtab === 'truefalse') initEthicsTfGame();
  else if (subtab === 'traffic_eco') renderTrafficEcoTab();
}

// ========================================================
// TAB 1: 12 BÀI HỌC THÓI QUEN ĐẸP
// ========================================================
function renderEthicsLessonsTab() {
  const grid = document.getElementById('ethicsLessonsGrid');
  if (!grid) return;
  grid.innerHTML = '';

  ETHICS_LESSONS_DATA.forEach(item => {
    const learned = typeof explorerState !== 'undefined' && explorerState.learnedIds.includes(item.id);
    const card = document.createElement('div');
    card.className = `ethics-lesson-card ${learned ? 'is-learned' : ''}`;
    card.innerHTML = `
      <div class="ethics-card-top">
        <span class="ethics-badge">${item.badge}</span>
        <span class="ethics-star">${learned ? '⭐' : '☆'}</span>
      </div>
      ${item.image ? `<div class="ethics-card-illus"><img src="${item.image}" alt="${item.title}" loading="lazy"></div>` : `<div class="ethics-icon">${item.icon}</div>`}
      <h4 class="ethics-title">${item.title}</h4>
      <div class="ethics-ja">🇯🇵 ${item.ja}</div>
      <p class="ethics-summary">${item.summary}</p>
      <div class="ethics-practice">🌱 ${item.practice}</div>
      <div class="ethics-hear-hint">🔊 Chạm để nghe bài học</div>
    `;

    card.addEventListener('click', () => {
      stopEthicsAutoPlay();
      window.soundMgr.playClick();
      window.soundMgr.playAudioFile(item.audioKey, null, `${item.title}. ${item.summary}`);
      if (typeof markWordLearned === 'function') {
        const isNew = markWordLearned(item.id);
        if (isNew) {
          addEthicsScore(2);
          card.classList.add('is-learned');
          const starEl = card.querySelector('.ethics-star');
          if (starEl) starEl.innerText = '⭐';
          if (typeof showToast === 'function') showToast(`⭐ +2 Sao! Bảo Long đã học: "${item.badge}"!`);
        } else if (typeof showToast === 'function') {
          showToast(`💝 ${item.title}`);
        }
      }
    });

    grid.appendChild(card);
  });

  const btnAuto = document.getElementById('btnAutoPlayEthics');
  if (btnAuto) {
    btnAuto.onclick = () => {
      if (ethicsAutoRunning || btnAuto.classList.contains('playing')) {
        stopEthicsAutoPlay();
        window.soundMgr.stopAll();
        return;
      }
      stopEthicsAutoPlay();
      ethicsAutoRunning = true;
      btnAuto.classList.add('playing');
      btnAuto.innerHTML = '<span>⏹️</span> Dừng nghe';
      let idx = 0;
      const cards = document.querySelectorAll('#ethicsLessonsGrid .ethics-lesson-card');

      function playNext() {
        if (!ethicsAutoRunning) return;
        if (idx >= ETHICS_LESSONS_DATA.length) {
          stopEthicsAutoPlay();
          if (typeof showToast === 'function') showToast(`🎉 Bảo Long đã nghe hết ${ETHICS_LESSONS_DATA.length} bài học Đạo Đức rồi!`);
          return;
        }
        document.querySelectorAll('#ethicsLessonsGrid .ethics-lesson-card').forEach(c => c.classList.remove('is-speaking-active'));
        if (cards[idx]) {
          cards[idx].classList.add('is-speaking-active');
          cards[idx].scrollIntoView({ behavior: 'smooth', block: 'nearest' });
        }
        const cur = ETHICS_LESSONS_DATA[idx];
        if (typeof markWordLearned === 'function') markWordLearned(cur.id);
        window.soundMgr.playAudioFile(cur.audioKey, () => {
          if (!ethicsAutoRunning) return;
          idx++;
          ethicsAutoTimer = setTimeout(playNext, 650);
        }, cur.title);
      }
      playNext();
    };
  }
}

// ========================================================
// TAB 2: XỬ LÝ TÌNH HUỐNG NHẬP VAI (8 TÌNH HUỐNG)
// ========================================================
function initEthicsSituationsGame() {
  ethicsSitQuestions = shuffleArray(ETHICS_SITUATIONS_DATA).slice(0, 8);
  ethicsSitIndex = 0;
  ethicsSitScore = 0;

  document.getElementById('ethicsSitPlayStage').style.display = 'block';
  document.getElementById('ethicsSitVictoryStage').style.display = 'none';
  loadEthicsSituationQuestion();
}

function loadEthicsSituationQuestion() {
  if (ethicsSitIndex >= ethicsSitQuestions.length) {
    if (typeof fireConfetti === 'function') fireConfetti();
    window.soundMgr.playVictory();
    window.soundMgr.playAudioFile('cheer_ethics_win', null, 'Hoan hô Bảo Long công dân nhí ngoan ngoãn!');
    window.markDailyStep?.('play');
    if (typeof awardStars === 'function') awardStars(15, 'Chuyên gia Xử Lý Tình Huống Đạo Đức!');

    document.getElementById('ethicsSitPlayStage').style.display = 'none';
    document.getElementById('ethicsSitVictoryStage').style.display = 'block';
    document.getElementById('ethicsSitVictoryScore').innerText =
      `Bé Bảo Long đạt ${ethicsSitScore} điểm cách cư xử văn minh (+15 ⭐ vào Kho Báu)!`;
    return;
  }

  const q = ethicsSitQuestions[ethicsSitIndex];
  document.getElementById('ethicsSitProgressText').innerText = `Tình huống ${ethicsSitIndex + 1} / ${ethicsSitQuestions.length}`;
  document.getElementById('ethicsSitScoreText').innerText = `⭐ ${ethicsSitScore} điểm`;

  document.getElementById('ethicsSitBadge').innerText = q.badge;
  const sitIconEl = document.getElementById('ethicsSitIcon');
  if (sitIconEl) {
    sitIconEl.innerHTML = q.image
      ? `<div class="ethics-sit-illus"><img src="${q.image}" alt="${q.badge}" loading="lazy"></div>`
      : q.icon;
  }
  document.getElementById('ethicsSitQuestion').innerText = q.question;

  const myNav = window.appNavEpoch || 0;
  const myEth = ethicsEpoch;

  const optsWrap = document.getElementById('ethicsSitOptionsWrap');
  optsWrap.innerHTML = '';
  const choices = shuffleArray(q.options);
  let sitLocked = false;
  const qCardEl = document.querySelector('#ethicsPaneSituations .ethics-sit-card');
  const tourSteps = [{ key: q.audioKey, fallbackText: q.question, el: qCardEl, pauseAfterMs: 180 }];

  choices.forEach(opt => {
    const optKey = `ethics_${q.id}_${opt.isGood ? 'good' : 'bad'}`;
    const row = document.createElement('div');
    row.className = 'ethics-sit-opt-row';

    const btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'ethics-sit-option';

    const textSpan = document.createElement('span');
    textSpan.innerText = opt.text;
    btn.appendChild(textSpan);

    const spkBtn = document.createElement('button');
    spkBtn.type = 'button';
    spkBtn.className = 'quiz-opt-speak-btn';
    spkBtn.setAttribute('aria-label', 'Nghe lựa chọn');
    spkBtn.innerText = '🔊';
    spkBtn.addEventListener('click', (e) => {
      e.stopPropagation();
      window.soundMgr.playClick();
      window.soundMgr.playAudioFile(optKey, null, opt.text);
    });

    tourSteps.push({ key: optKey, fallbackText: opt.text, el: btn, pauseAfterMs: 140 });

    btn.addEventListener('click', () => {
      if (sitLocked || btn.classList.contains('correct') || btn.classList.contains('wrong')) return;
      window.soundMgr.stopAll();
      if (opt.isGood) {
        sitLocked = true;
        btn.classList.add('correct');
        ethicsSitScore += 10;
        addEthicsScore(10);
        window.recordAnswer?.(`eth_${q.id}`, true, { label: q.badge, mode: 'ethics', audioKey: q.audioKey });
        document.getElementById('ethicsSitScoreText').innerText = `⭐ ${ethicsSitScore} điểm`;
        window.soundMgr.playCorrect();
        if (typeof fireConfetti === 'function') fireConfetti();
        if (typeof showToast === 'function') showToast(`🌟 ${opt.feedback}`);

        window.soundMgr.playPraiseThen(false,
          () => (window.appNavEpoch || 0) === myNav && ethicsEpoch === myEth,
          () => {
            ethicsSitIndex++;
            loadEthicsSituationQuestion();
          }
        );
      } else {
        btn.classList.add('wrong');
        window.recordAnswer?.(`eth_${q.id}`, false, { label: q.badge, mode: 'ethics', audioKey: q.audioKey });
        window.soundMgr.playWrong();
        window.soundMgr.speakTryAgain();
        if (typeof showToast === 'function') showToast(`💡 ${opt.feedback}`);
      }
    });
    row.appendChild(btn);
    row.appendChild(spkBtn);
    optsWrap.appendChild(row);
  });

  const playSitTour = () => window.soundMgr.playChoiceTour(tourSteps);
  document.getElementById('btnHearEthicsSit').onclick = () => {
    window.soundMgr.playClick();
    playSitTour();
  };
  setTimeout(() => {
    if ((window.appNavEpoch || 0) === myNav && ethicsEpoch === myEth) {
      playSitTour();
    }
  }, 60);
}

// ========================================================
// TAB 3: GAME NÊN LÀM HAY KHÔNG NÊN LÀM (10 CÂU)
// ========================================================
function initEthicsTfGame() {
  ethicsTfQuestions = shuffleArray(ETHICS_TF_DATA).slice(0, 10);
  ethicsTfIndex = 0;
  ethicsTfScore = 0;
  ethicsTfStreak = 0;

  document.getElementById('ethicsTfPlayStage').style.display = 'block';
  document.getElementById('ethicsTfVictoryStage').style.display = 'none';
  loadEthicsTfQuestion();
}

function loadEthicsTfQuestion() {
  if (ethicsTfIndex >= ethicsTfQuestions.length) {
    if (typeof fireConfetti === 'function') fireConfetti();
    window.soundMgr.playVictory();
    window.soundMgr.playAudioFile('cheer_ethics_win', null, 'Hoan hô Bảo Long!');
    window.markDailyStep?.('play');
    if (typeof awardStars === 'function') awardStars(15, 'Hoàn thành Game Nên hay Không Nên!');

    document.getElementById('ethicsTfPlayStage').style.display = 'none';
    document.getElementById('ethicsTfVictoryStage').style.display = 'block';
    document.getElementById('ethicsTfVictoryScore').innerText =
      `Bảo Long đạt ${ethicsTfScore} điểm (+15 ⭐ vào Kho Báu)!`;
    return;
  }

  const q = ethicsTfQuestions[ethicsTfIndex];
  document.getElementById('ethicsTfProgressText').innerText = `Câu ${ethicsTfIndex + 1} / ${ethicsTfQuestions.length}`;
  document.getElementById('ethicsTfStreakBadge').innerText = `🔥 Chuỗi x${ethicsTfStreak}`;
  document.getElementById('ethicsTfScoreText').innerText = `⭐ ${ethicsTfScore} điểm`;

  document.getElementById('ethicsTfIcon').innerText = q.icon;
  document.getElementById('ethicsTfText').innerText = q.text;

  const myNav = window.appNavEpoch || 0;
  const myEth = ethicsEpoch;
  const btnYes = document.getElementById('btnEthicsShouldDo');
  const btnNo = document.getElementById('btnEthicsShouldNot');
  const tfCardEl = document.querySelector('#ethicsPaneTrueFalse .ethics-sit-card');
  btnYes.classList.remove('correct', 'wrong');
  btnNo.classList.remove('correct', 'wrong');
  let locked = false;

  const tfTourSteps = [
    { key: q.audioKey, fallbackText: q.text, el: tfCardEl, pauseAfterMs: 160 },
    { key: 'ethics_tf_yes', fallbackText: 'Nên làm', el: btnYes, pauseAfterMs: 110 },
    { key: 'ethics_tf_no', fallbackText: 'Không nên', el: btnNo, pauseAfterMs: 80 }
  ];
  const playTfTour = () => window.soundMgr.playChoiceTour(tfTourSteps);

  document.getElementById('btnHearEthicsTf').onclick = () => {
    window.soundMgr.playClick();
    playTfTour();
  };
  const spkYes = document.getElementById('btnSpeakTfYes');
  const spkNo = document.getElementById('btnSpeakTfNo');
  if (spkYes) spkYes.onclick = (e) => {
    e.stopPropagation();
    window.soundMgr.playClick();
    window.soundMgr.playAudioFile('ethics_tf_yes', null, 'Nên làm');
  };
  if (spkNo) spkNo.onclick = (e) => {
    e.stopPropagation();
    window.soundMgr.playClick();
    window.soundMgr.playAudioFile('ethics_tf_no', null, 'Không nên');
  };

  setTimeout(() => {
    if ((window.appNavEpoch || 0) === myNav && ethicsEpoch === myEth) {
      playTfTour();
    }
  }, 60);

  function answer(choiceShouldDo, btnEl) {
    if (locked || btnEl.classList.contains('correct') || btnEl.classList.contains('wrong')) return;
    window.soundMgr.stopAll();
    if (choiceShouldDo === q.shouldDo) {
      locked = true;
      btnEl.classList.add('correct');
      ethicsTfStreak++;
      const pts = ethicsTfStreak >= 3 ? 15 : 10;
      ethicsTfScore += pts;
      addEthicsScore(pts);
      window.recordAnswer?.(`eth_${q.id}`, true, { label: q.text, mode: 'ethics', audioKey: q.audioKey });
      document.getElementById('ethicsTfStreakBadge').innerText = `🔥 Chuỗi x${ethicsTfStreak}`;
      document.getElementById('ethicsTfScoreText').innerText = `⭐ ${ethicsTfScore} điểm`;

      window.soundMgr.playCorrect();
      if (typeof fireConfetti === 'function') fireConfetti();
      if (typeof showToast === 'function') showToast(`✅ Chuẩn xác! ${q.reason}`);

      window.soundMgr.playPraiseThen(ethicsTfStreak >= 3,
        () => (window.appNavEpoch || 0) === myNav && ethicsEpoch === myEth,
        () => {
          ethicsTfIndex++;
          loadEthicsTfQuestion();
        }
      );
    } else {
      ethicsTfStreak = 0;
      document.getElementById('ethicsTfStreakBadge').innerText = `🔥 Chuỗi x0`;
      btnEl.classList.add('wrong');
      window.recordAnswer?.(`eth_${q.id}`, false, { label: q.text, mode: 'ethics', audioKey: q.audioKey });
      window.soundMgr.playWrong();
      window.soundMgr.speakTryAgain();
      if (typeof showToast === 'function') showToast(`💡 Nghĩ kỹ nhé: ${q.reason}`);
    }
  }

  const bindKeyActivate = (el, fn) => {
    el.onclick = fn;
    el.onkeydown = (e) => {
      if (e.key === 'Enter' || e.key === ' ') {
        e.preventDefault();
        fn();
      }
    };
  };
  bindKeyActivate(btnYes, () => answer(true, btnYes));
  bindKeyActivate(btnNo, () => answer(false, btnNo));
}

// ========================================================
// TAB 4: ĐÈN GIAO THÔNG THÔNG MINH & PHÂN LOẠI RÁC XANH
// ========================================================
const TL_CAR_SVG = '<svg width="58" height="32" viewBox="0 0 64 36" aria-hidden="true"><rect x="6" y="14" width="48" height="14" rx="5" fill="#ef4444"/><path d="M16 14 L22 5 H42 L48 14 Z" fill="#fca5a5"/><rect x="20" y="7" width="10" height="6" rx="1.5" fill="#e0f2fe"/><rect x="33" y="7" width="11" height="6" rx="1.5" fill="#e0f2fe"/><circle cx="17" cy="29" r="5" fill="#0f172a"/><circle cx="17" cy="29" r="2" fill="#cbd5e1"/><circle cx="44" cy="29" r="5" fill="#0f172a"/><circle cx="44" cy="29" r="2" fill="#cbd5e1"/><circle cx="53" cy="19" r="2.5" fill="#fef08a"/></svg>';

function renderTrafficEcoTab() {
  // Interactive Traffic Light with white stop-line & forward-facing SVG car
  const lane = document.querySelector('.tl-road-lane');
  if (lane && !lane.querySelector('.tl-stop-line')) {
    const stopLine = document.createElement('div');
    stopLine.className = 'tl-stop-line';
    const crosswalk = document.createElement('div');
    crosswalk.className = 'tl-crosswalk';
    lane.insertBefore(crosswalk, lane.firstChild);
    lane.insertBefore(stopLine, crosswalk);
  }
  const btns = document.querySelectorAll('.tl-light-btn');
  const carEl = document.getElementById('trafficSimCar');
  if (carEl && !carEl.querySelector('svg')) {
    carEl.innerHTML = TL_CAR_SVG;
  }
  const statusEl = document.getElementById('trafficSimStatus');

  btns.forEach(btn => {
    btn.onclick = () => {
      const color = btn.dataset.color;
      btns.forEach(b => b.classList.remove('lit'));
      btn.classList.add('lit');
      window.soundMgr.playClick();

      if (color === 'red') {
        if (carEl) {
          carEl.classList.remove('go', 'slow');
          carEl.classList.add('stop');
        }
        if (statusEl) statusEl.innerText = '🔴 ĐÈN ĐỎ: TẤT CẢ DỪNG LẠI NGAY TRƯỚC VẠCH TRẮNG!';
        window.soundMgr.playAudioFile('ethics_tl_red', null, 'Đèn đỏ, dừng lại an toàn!');
      } else if (color === 'yellow') {
        if (carEl) {
          carEl.classList.remove('go', 'stop');
          carEl.classList.add('slow');
        }
        if (statusEl) statusEl.innerText = '🟡 ĐÈN VÀNG: ĐI CHẬM LẠI VÀ CHÚ Ý QUAN SÁT!';
        window.soundMgr.playAudioFile('ethics_tl_yellow', null, 'Đèn vàng, đi chậm lại cẩn thận!');
      } else if (color === 'green') {
        if (carEl) {
          carEl.classList.remove('stop', 'slow');
          carEl.classList.add('go');
        }
        if (statusEl) statusEl.innerText = '🟢 ĐÈN XANH: ĐƯỢC PHÉP ĐI AN TOÀN!';
        window.soundMgr.playAudioFile('ethics_tl_green', null, 'Đèn xanh, được phép đi an toàn!');
      }
    };
  });

  initEcoSortingGame();
}

function initEcoSortingGame() {
  ecoQueue = shuffleArray(ECO_TRASH_ITEMS).slice(0, 8);
  ecoIndex = 0;
  ecoScore = 0;

  document.getElementById('ecoGamePlay').style.display = 'block';
  document.getElementById('ecoGameVictory').style.display = 'none';
  loadNextEcoItem();
}

function loadNextEcoItem() {
  if (ecoIndex >= ecoQueue.length) {
    if (typeof fireConfetti === 'function') fireConfetti();
    window.soundMgr.playVictory();
    window.soundMgr.playAudioFile('ethics_eco_correct', null, 'Bảo Long phân loại rác chuẩn quá!');
    window.markDailyStep?.('play');
    if (typeof awardStars === 'function') awardStars(12, 'Chiến Binh Môi Trường Xanh!');

    const descEl = document.getElementById('ecoVictoryDesc');
    if (descEl) descEl.innerText = `Con đã phân loại đúng tất cả ${ecoQueue.length} món rác (+12 ⭐)! Trái Đất cảm ơn Bảo Long nhiều lắm!`;
    document.getElementById('ecoGamePlay').style.display = 'none';
    document.getElementById('ecoGameVictory').style.display = 'block';
    return;
  }

  const item = ecoQueue[ecoIndex];
  const myNav = window.appNavEpoch || 0;
  const myEth = ethicsEpoch;
  document.getElementById('ecoProgressText').innerText = `Món đồ ${ecoIndex + 1} / ${ecoQueue.length}`;
  document.getElementById('ecoScoreText').innerText = `⭐ ${ecoScore} điểm`;
  document.getElementById('ecoTrashEmoji').innerText = item.emoji;
  document.getElementById('ecoTrashName').innerText = item.name;
  let ecoLocked = false;

  const targetEl = document.getElementById('ecoTrashTarget');
  const orgEl = document.querySelector('.eco-bin-btn[data-bin="organic"]');
  const recEl = document.querySelector('.eco-bin-btn[data-bin="recycle"]');
  const hazEl = document.querySelector('.eco-bin-btn[data-bin="hazard"]');

  const ecoTourSteps = [
    { key: `ethics_${item.id}`, fallbackText: `${item.name}, bỏ vào thùng nào?`, el: targetEl, pauseAfterMs: 160 },
    { key: 'ethics_bin_organic', fallbackText: 'Rác hữu cơ, rác đốt được', el: orgEl, pauseAfterMs: 100 },
    { key: 'ethics_bin_recycle', fallbackText: 'Rác tái chế', el: recEl, pauseAfterMs: 100 },
    { key: 'ethics_bin_hazard', fallbackText: 'Pin và rác đặc biệt', el: hazEl, pauseAfterMs: 80 }
  ];
  const playEcoTour = () => window.soundMgr.playChoiceTour(ecoTourSteps);

  const btnHearEco = document.getElementById('btnHearEcoItem');
  if (btnHearEco) btnHearEco.onclick = () => { window.soundMgr.playClick(); playEcoTour(); };
  if (targetEl) targetEl.onclick = () => { window.soundMgr.playClick(); playEcoTour(); };
  setTimeout(() => {
    if ((window.appNavEpoch || 0) === myNav && ethicsEpoch === myEth) playEcoTour();
  }, 60);

  const binLabelsVi = { organic: 'Rác hữu cơ, rác đốt được', recycle: 'Rác tái chế', hazard: 'Pin và rác đặc biệt' };
  document.querySelectorAll('.quiz-opt-speak-btn[data-bin-speak]').forEach(sb => {
    sb.onclick = (e) => {
      e.stopPropagation();
      const b = sb.dataset.binSpeak;
      window.soundMgr.playClick();
      window.soundMgr.playAudioFile(`ethics_bin_${b}`, null, binLabelsVi[b] || 'Thùng rác');
    };
  });

  document.querySelectorAll('.eco-bin-btn').forEach(btn => {
    btn.classList.remove('correct', 'wrong');
    const chooseBin = () => {
      if (ecoLocked || btn.classList.contains('correct') || btn.classList.contains('wrong')) return;
      window.soundMgr.stopAll();
      if (btn.dataset.bin === item.bin) {
        ecoLocked = true;
        btn.classList.add('correct');
        ecoScore += 10;
        addEthicsScore(10);
        window.recordAnswer?.(`eth_${item.id}`, true, { label: item.name, mode: 'ethics', audioKey: `ethics_${item.id}` });
        document.getElementById('ecoScoreText').innerText = `⭐ ${ecoScore} điểm`;
        window.soundMgr.playCorrect();
        if (typeof fireConfetti === 'function') fireConfetti();
        if (typeof showToast === 'function') showToast(`♻️ Tuyệt vời! "${item.name}" bỏ vào ${item.binName}!`);

        window.soundMgr.playPraiseThen(false,
          () => (window.appNavEpoch || 0) === myNav && ethicsEpoch === myEth,
          () => {
            ecoIndex++;
            loadNextEcoItem();
          }
        );
      } else {
        btn.classList.add('wrong');
        window.recordAnswer?.(`eth_${item.id}`, false, { label: item.name, mode: 'ethics', audioKey: `ethics_${item.id}` });
        window.soundMgr.playWrong();
        window.soundMgr.speakTryAgain();
        if (typeof showToast === 'function') showToast(`💡 Chưa đúng rồi! Gợi ý: "${item.name}" — hãy xem vỏ chai, thức ăn thừa hay pin nhé!`);
      }
    };
    btn.onclick = chooseBin;
    btn.onkeydown = (e) => {
      if (e.key === 'Enter' || e.key === ' ') {
        e.preventDefault();
        chooseBin();
      }
    };
  });
}
