"""Everyday Chinese - 30 days, 5 short sentences a day. HSK 1 words only (a few extras are declared).
Same sentence format as content_hsk1.py: 汉字|pin.yin tokens, punctuation as its own token."""
from content_hsk1 import S, EXTRA_WORDS as _E1, NAMES as _N1

EXTRA_WORDS = dict(_E1)
EXTRA_WORDS.update({"越南语": ("Yuè.nán.yǔ", "Vietnamese (language)")})
NAMES = set(_N1)

D = lambda n, title, title_zh, sound, sents: {"id": f"d{n:02d}", "num": n, "title": title, "title_zh": title_zh,
                                              "sound": sound, "sentences": sents}

DAYS = [
  D(1, "Hello", "打招呼", "你好 is two 3rd tones: say <b>ní hǎo</b>.", [
    S("你好|nǐ.hǎo ！", "Hello!", "say: ní hǎo"),
    S("您好|nín.hǎo ！", "Hello! (polite, to older people or clients)"),
    S("你好|nǐ.hǎo 吗|ma ？", "How are you?"),
    S("我|wǒ 很|hěn 好|hǎo ， 谢谢|xiè.xie ！", "I'm fine, thank you!"),
    S("再见|zài.jiàn ！", "Goodbye!")]),
  D(2, "Your name", "名字", "认识 <b>rènshi</b>: r sounds like the “s” in “pleasure”. 是 <b>shì</b>: curl your tongue back.", [
    S("你|nǐ 叫|jiào 什么|shén.me 名字|míng.zi ？", "What's your name?"),
    S("我|wǒ 叫|jiào 玲|Líng 。", "My name is Linh."),
    S("你|nǐ 是|shì 哪|nǎ 国|guó 人|rén ？", "Which country are you from?"),
    S("我|wǒ 是|shì 越南|Yuè.nán 人|rén 。", "I'm Vietnamese."),
    S("认识|rèn.shi 你|nǐ 很|hěn 高兴|gāo.xìng ！", "Nice to meet you!")]),
  D(3, "Thank you & sorry", "谢谢和对不起", "不 becomes <b>bú</b> before a 4th tone: 不客气 bú kèqi.", [
    S("谢谢|xiè.xie ！", "Thank you!"),
    S("不客气|bú.kè.qi 。", "You're welcome."),
    S("对不起|duì.bu.qǐ ！", "Sorry!"),
    S("没关系|méi.guān.xi 。", "That's OK."),
    S("没事|méi.shì 。", "No problem. / I'm fine.")]),
  D(4, "Numbers", "数字", "四 <b>sì</b> (4) and 十 <b>shí</b> (10): s is flat, sh is curled. Don't mix them up when you pay!", [
    S("一|yī 、 二|èr 、 三|sān 、 四|sì 、 五|wǔ 。", "One, two, three, four, five."),
    S("六|liù 、 七|qī 、 八|bā 、 九|jiǔ 、 十|shí 。", "Six, seven, eight, nine, ten."),
    S("你|nǐ 今年|jīn.nián 多|duō 大|dà ？", "How old are you?"),
    S("我|wǒ 三十|sān.shí 岁|suì 。", "I'm thirty."),
    S("你|nǐ 的|de 手机|shǒu.jī 号|hào 是|shì 多少|duō.shao ？", "What's your phone number?")]),
  D(5, "Family", "家人", "女 <b>nǚ</b>: say “ee” with rounded lips, as if you were going to whistle.", [
    S("你|nǐ 家|jiā 有|yǒu 几|jǐ 口|kǒu 人|rén ？", "How many people are in your family?"),
    S("我|wǒ 家|jiā 有|yǒu 四|sì 口|kǒu 人|rén 。", "There are four of us."),
    S("这|zhè 是|shì 我|wǒ 妈妈|mā.ma 。", "This is my mum."),
    S("他|tā 是|shì 我|wǒ 哥哥|gē.ge 。", "He's my older brother."),
    S("我|wǒ 有|yǒu 一|yí 个|gè 女儿|nǚ.ér 。", "I have a daughter.")]),
  D(6, "What time is it?", "时间", "x in 星期 <b>xīngqī</b> and 现在 <b>xiànzài</b>: smile and hiss softly.", [
    S("现在|xiàn.zài 几|jǐ 点|diǎn ？", "What time is it now?"),
    S("现在|xiàn.zài 八|bā 点|diǎn 半|bàn 。", "It's half past eight."),
    S("今天|jīn.tiān 星期|xīng.qī 几|jǐ ？", "What day is it today?"),
    S("今天|jīn.tiān 星期|xīng.qī 六|liù 。", "It's Saturday."),
    S("明天|míng.tiān 见|jiàn ！", "See you tomorrow!")]),
  D(7, "Eating", "吃饭", "吃 <b>chī</b>: curl your tongue; the vowel is a buzz, not “chee”.", [
    S("你|nǐ 想|xiǎng 吃|chī 什么|shén.me ？", "What would you like to eat?"),
    S("我|wǒ 想|xiǎng 吃|chī 饺子|jiǎo.zi 。", "I'd like some dumplings."),
    S("我|wǒ 要|yào 米饭|mǐ.fàn 。", "I'd like rice."),
    S("这个|zhè.ge 很|hěn 好吃|hǎo.chī ！", "This is delicious!"),
    S("我|wǒ 吃|chī 好|hǎo 了|le ， 谢谢|xiè.xie ！", "I've had enough, thank you!")]),
  D(8, "Drinks", "喝什么", "喝 <b>hē</b>: h is a soft rough sound from the back of the throat.", [
    S("你|nǐ 喝|hē 什么|shén.me ？", "What would you like to drink?"),
    S("我|wǒ 喝|hē 水|shuǐ 。", "I'll have water."),
    S("你|nǐ 喜欢|xǐ.huan 喝|hē 茶|chá 吗|ma ？", "Do you like tea?"),
    S("我|wǒ 非常|fēi.cháng 喜欢|xǐ.huan 。", "I really like it."),
    S("不要|bú.yào 了|le ， 谢谢|xiè.xie 。", "No more for me, thanks.")]),
  D(9, "Shopping", "买东西", "买 <b>mǎi</b> (buy, 3rd tone) and 卖 <b>mài</b> (sell, 4th tone): the tone changes the meaning!", [
    S("这个|zhè.ge 多少|duō.shao 钱|qián ？", "How much is this?"),
    S("二十|èr.shí 块|kuài 。", "Twenty yuan."),
    S("太|tài 贵|guì 了|le ！", "That's too expensive!"),
    S("便宜|pián.yi 一点儿|yì.diǎn.r 吧|ba ！", "A bit cheaper, please!"),
    S("好|hǎo ， 我|wǒ 买|mǎi 这个|zhè.ge 。", "OK, I'll take this one.")]),
  D(10, "Where are you?", "在哪儿", "哪儿 <b>nǎr</b>: just curl your tongue at the end. No extra syllable.", [
    S("你|nǐ 在|zài 哪儿|nǎ.r ？", "Where are you?"),
    S("我|wǒ 在|zài 家|jiā 。", "I'm at home."),
    S("你|nǐ 家|jiā 在|zài 哪儿|nǎ.r ？", "Where do you live?"),
    S("我|wǒ 家|jiā 在|zài 学校|xué.xiào 那边|nà.biān 。", "I live over by the school."),
    S("请问|qǐng.wèn ， 书店|shū.diàn 在|zài 哪儿|nǎ.r ？", "Excuse me, where is the bookshop?")]),
  D(11, "Weather", "天气", "热 <b>rè</b>: a curled r, like “s” in “pleasure”. 冷 <b>lěng</b> ends with -ng, like “sung”.", [
    S("今天|jīn.tiān 天气|tiān.qì 怎么样|zěn.me.yàng ？", "What's the weather like today?"),
    S("今天|jīn.tiān 很|hěn 热|rè 。", "It's hot today."),
    S("明天|míng.tiān 很|hěn 冷|lěng 。", "It will be cold tomorrow."),
    S("下雨|xià.yǔ 了|le 。", "It's raining."),
    S("今天|jīn.tiān 天气|tiān.qì 真|zhēn 好|hǎo ！", "The weather is really nice today!")]),
  D(12, "Hobbies", "爱好", "也喜欢 = 3 + 3: say <b>yé xǐhuan</b>.", [
    S("你|nǐ 喜欢|xǐ.huan 做|zuò 什么|shén.me ？", "What do you like doing?"),
    S("我|wǒ 喜欢|xǐ.huan 看|kàn 书|shū 。", "I like reading."),
    S("我|wǒ 也|yě 喜欢|xǐ.huan 唱|chàng 歌|gē 。", "I also like singing.", "yě xǐhuan → yé xǐhuan"),
    S("你|nǐ 喜欢|xǐ.huan 看|kàn 电影|diàn.yǐng 吗|ma ？", "Do you like watching films?"),
    S("我|wǒ 很|hěn 喜欢|xǐ.huan ， 你|nǐ 呢|ne ？", "I love it. And you?")]),
  D(13, "Your job", "工作", "做 <b>zuò</b> (to do) and 坐 <b>zuò</b> (to sit) sound exactly the same. Context tells them apart.", [
    S("你|nǐ 做|zuò 什么|shén.me 工作|gōng.zuò ？", "What do you do?"),
    S("我|wǒ 是|shì 老师|lǎo.shī 。", "I'm a teacher."),
    S("你|nǐ 在|zài 哪儿|nǎ.r 工作|gōng.zuò ？", "Where do you work?"),
    S("我|wǒ 在|zài 大学|dà.xué 工作|gōng.zuò 。", "I work at a university."),
    S("我|wǒ 今天|jīn.tiān 很|hěn 忙|máng 。", "I'm very busy today.")]),
  D(14, "Learning Chinese", "学汉语", "字 <b>zì</b>: z is like “ds” in “cards”; the i is a buzz, not “ee”.", [
    S("我|wǒ 在|zài 学习|xué.xí 汉语|Hàn.yǔ 。", "I'm learning Chinese."),
    S("我|wǒ 会|huì 说|shuō 一点儿|yì.diǎn.r 汉语|Hàn.yǔ 。", "I can speak a little Chinese."),
    S("这个|zhè.ge 字|zì 怎么|zěn.me 读|dú ？", "How do you read this character?"),
    S("请|qǐng 再|zài 说|shuō 一下|yí.xià 。", "Could you say it again, please?"),
    S("对不起|duì.bu.qǐ ， 我|wǒ 不|bù 知道|zhī.dào 。", "Sorry, I don't know.")]),
  D(15, "Making friends on HelloTalk", "交朋友", "学 <b>xué</b>: x + üe. Round your lips for ü.", [
    S("你好|nǐ.hǎo ， 我|wǒ 想|xiǎng 学习|xué.xí 汉语|Hàn.yǔ 。", "Hi, I'd like to learn Chinese."),
    S("我们|wǒ.men 可以|kě.yǐ 做|zuò 朋友|péng.you 吗|ma ？", "Can we be friends?"),
    S("你|nǐ 想|xiǎng 学|xué 越南语|Yuè.nán.yǔ 吗|ma ？", "Would you like to learn Vietnamese?"),
    S("请|qǐng 听|tīng 一下|yí.xià 我|wǒ 说|shuō 的|de 汉语|Hàn.yǔ 。", "Please listen to my Chinese."),
    S("我|wǒ 说|shuō 的|de 对|duì 吗|ma ？", "Did I say it right?")]),
  D(16, "On the phone", "打电话", "谁 is usually said <b>shéi</b>. 不在 = <b>bú zài</b>.", [
    S("喂|wéi ， 你好|nǐ.hǎo ！", "Hello? (on the phone)"),
    S("请问|qǐng.wèn ， 你|nǐ 是|shì 谁|shéi ？", "Sorry, who's calling?"),
    S("我|wǒ 是|shì 玲|Líng 。", "It's Linh."),
    S("他|tā 现在|xiàn.zài 不|bú 在|zài 。", "He isn't here right now."),
    S("我|wǒ 晚上|wǎn.shang 给|gěi 你|nǐ 打电话|dǎ.diàn.huà 。", "I'll call you this evening.")]),
  D(17, "Making plans", "约时间", "吧 <b>ba</b> is light and short. It turns a sentence into a friendly suggestion.", [
    S("你|nǐ 明天|míng.tiān 有|yǒu 时间|shí.jiān 吗|ma ？", "Are you free tomorrow?"),
    S("有|yǒu ， 什么|shén.me 事|shì ？", "Yes, what's up?"),
    S("我们|wǒ.men 去|qù 看|kàn 电影|diàn.yǐng 吧|ba ！", "Let's go and see a film!"),
    S("几|jǐ 点|diǎn ？", "What time?"),
    S("下午|xià.wǔ 三|sān 点|diǎn ， 电影院|diàn.yǐng.yuàn 见|jiàn ！", "3 p.m., see you at the cinema!")]),
  D(18, "Taking a taxi", "坐出租车", "出租车 <b>chūzūchē</b>: curled ch, flat z, curled ch.", [
    S("我|wǒ 坐|zuò 出租车|chū.zū.chē 去|qù 。", "I'll go by taxi."),
    S("请|qǐng 去|qù 这个|zhè.ge 饭店|fàn.diàn 。", "To this hotel, please."),
    S("到|dào 了|le 吗|ma ？", "Are we there yet?"),
    S("到|dào 了|le ！", "We're here!"),
    S("多少|duō.shao 钱|qián ？", "How much is it?")]),
  D(19, "How do you feel?", "心情", "有点儿 = 3 + 3: say <b>yóudiǎnr</b>.", [
    S("我|wǒ 今天|jīn.tiān 很|hěn 高兴|gāo.xìng ！", "I'm very happy today!"),
    S("我|wǒ 有点儿|yǒu.diǎn.r 忙|máng 。", "I'm a bit busy.", "yǒudiǎnr → yóudiǎnr"),
    S("我|wǒ 不|bú 太|tài 好|hǎo 。", "I'm not so good."),
    S("我|wǒ 想|xiǎng 休息|xiū.xi 一下|yí.xià 。", "I want to rest for a bit."),
    S("我|wǒ 想|xiǎng 回|huí 家|jiā 睡觉|shuì.jiào 。", "I want to go home and sleep.")]),
  D(20, "Feeling ill", "生病", "医院 <b>yīyuàn</b>: a high flat yī, then yuàn with rounded lips.", [
    S("你|nǐ 怎么|zěn.me 了|le ？", "What's wrong?"),
    S("我|wǒ 生病|shēng.bìng 了|le 。", "I'm ill."),
    S("去|qù 医院|yī.yuàn 看看|kàn.kan 吧|ba 。", "Go and see a doctor at the hospital."),
    S("医生|yī.shēng 说|shuō 多|duō 喝|hē 水|shuǐ 。", "The doctor says drink lots of water."),
    S("你|nǐ 好好|hǎo.hǎo 休息|xiū.xi 。", "Get some good rest.")]),
  D(21, "Friends", "朋友", "朋友 <b>péngyou</b>: the second syllable is light (neutral tone).", [
    S("他|tā 是|shì 我|wǒ 的|de 好|hǎo 朋友|péng.you 。", "He's my good friend."),
    S("我们|wǒ.men 是|shì 同学|tóng.xué 。", "We're classmates."),
    S("她|tā 很|hěn 漂亮|piào.liang 。", "She's very pretty."),
    S("你|nǐ 有|yǒu 中国|Zhōng.guó 朋友|péng.you 吗|ma ？", "Do you have Chinese friends?"),
    S("我|wǒ 有|yǒu 很|hěn 多|duō 中国|Zhōng.guó 朋友|péng.you 。", "I have lots of Chinese friends.")]),
  D(22, "Sunday", "星期天", "衣服 <b>yīfu</b> and 做饭 <b>zuòfàn</b>: f is the same as in English.", [
    S("星期天|xīng.qī.tiān 你|nǐ 做|zuò 什么|shén.me ？", "What do you do on Sundays?"),
    S("我|wǒ 去|qù 商店|shāng.diàn 买|mǎi 衣服|yī.fu 。", "I go shopping for clothes."),
    S("我|wǒ 在|zài 家|jiā 做饭|zuò.fàn 。", "I cook at home."),
    S("你|nǐ 想|xiǎng 去|qù 玩|wán 吗|ma ？", "Do you want to go out and have fun?"),
    S("好|hǎo 的|de ！ 我|wǒ 去|qù ！", "OK! I'm in!")]),
  D(23, "Yesterday", "昨天", "了 <b>le</b> is always light and short.", [
    S("昨天|zuó.tiān 你|nǐ 去|qù 哪儿|nǎ.r 了|le ？", "Where did you go yesterday?"),
    S("我|wǒ 去|qù 北京|Běi.jīng 了|le 。", "I went to Beijing."),
    S("我|wǒ 昨天|zuó.tiān 看见|kàn.jiàn 你|nǐ 了|le 。", "I saw you yesterday."),
    S("你|nǐ 什么|shén.me 时候|shí.hou 回|huí 家|jiā ？", "When are you going home?"),
    S("下|xià 个|gè 月|yuè 。", "Next month.")]),
  D(24, "Compliments", "夸人", "哪里哪里 = 3 + 3 twice: say <b>náli náli</b>. It is the polite answer to a compliment.", [
    S("你|nǐ 的|de 汉语|Hàn.yǔ 很|hěn 好|hǎo ！", "Your Chinese is very good!"),
    S("哪里|nǎ.lǐ 哪里|nǎ.lǐ ！", "Oh, not really!", "a modest reply to a compliment"),
    S("你|nǐ 的|de 衣服|yī.fu 真|zhēn 好看|hǎo.kàn ！", "Your clothes are really nice!"),
    S("你|nǐ 唱|chàng 歌|gē 很|hěn 好听|hǎo.tīng ！", "You sing beautifully!"),
    S("谢谢|xiè.xie ， 你|nǐ 太|tài 好|hǎo 了|le ！", "Thank you, you're so kind!")]),
  D(25, "Asking politely", "请问", "请 <b>qǐng</b>: q is like “ch” in “cheese”, said with a smile.", [
    S("请问|qǐng.wèn ， 这|zhè 是|shì 什么|shén.me ？", "Excuse me, what is this?"),
    S("我|wǒ 可以|kě.yǐ 坐|zuò 这儿|zhè.r 吗|ma ？", "May I sit here?"),
    S("可以|kě.yǐ ， 请|qǐng 坐|zuò ！", "Sure, please sit down!"),
    S("我|wǒ 能|néng 看看|kàn.kan 吗|ma ？", "May I have a look?"),
    S("请|qǐng 你|nǐ 写|xiě 一下|yí.xià 。", "Could you write it down, please?")]),
  D(26, "My day", "我的一天", "起床 <b>qǐchuáng</b>: q with a smile, then ch with the tongue curled.", [
    S("我|wǒ 早上|zǎo.shang 六|liù 点|diǎn 起床|qǐ.chuáng 。", "I get up at six in the morning."),
    S("我|wǒ 七|qī 点|diǎn 吃|chī 早饭|zǎo.fàn 。", "I have breakfast at seven."),
    S("八|bā 点|diǎn 上班|shàng.bān 。", "I start work at eight."),
    S("我|wǒ 五|wǔ 点|diǎn 半|bàn 下班|xià.bān 。", "I finish work at half past five."),
    S("晚上|wǎn.shang 十|shí 点|diǎn 睡觉|shuì.jiào 。", "I go to bed at ten at night.")]),
  D(27, "My home", "我的家", "住 <b>zhù</b>, 只 <b>zhī</b>, 书 <b>shū</b>: zh and sh are both said with the tongue curled back.", [
    S("我|wǒ 住|zhù 在|zài 河内|Hé.nèi 。", "I live in Hanoi."),
    S("我|wǒ 家|jiā 有|yǒu 一|yì 只|zhī 猫|māo 。", "We have a cat."),
    S("我|wǒ 的|de 房间|fáng.jiān 不|bú 大|dà 。", "My room isn't big."),
    S("桌子|zhuō.zi 上|shàng 有|yǒu 很|hěn 多|duō 书|shū 。", "There are lots of books on the desk."),
    S("欢迎|huān.yíng 你|nǐ 来|lái 我|wǒ 家|jiā ！", "You're welcome to come to my place!")]),
  D(28, "Saying goodbye", "告别", "好玩儿 <b>hǎowánr</b>: curl your tongue at the end of wán.", [
    S("我|wǒ 要|yào 回|huí 家|jiā 了|le 。", "I have to go home now."),
    S("很|hěn 晚|wǎn 了|le 。", "It's late."),
    S("今天|jīn.tiān 很|hěn 好玩儿|hǎo.wán.r ！", "Today was really fun!"),
    S("我们|wǒ.men 明天|míng.tiān 再|zài 见|jiàn 。", "Let's meet again tomorrow."),
    S("再见|zài.jiàn ！", "Bye!")]),
  D(29, "Introduce yourself", "自我介绍", "Review day: say all five sentences in a row, like a short speech.", [
    S("大家|dà.jiā 好|hǎo ！", "Hello, everyone!"),
    S("我|wǒ 叫|jiào 玲|Líng ， 是|shì 越南|Yuè.nán 人|rén 。", "My name is Linh, I'm Vietnamese."),
    S("我|wǒ 是|shì 大学|dà.xué 老师|lǎo.shī 。", "I'm a university teacher."),
    S("我|wǒ 喜欢|xǐ.huan 学习|xué.xí 汉语|Hàn.yǔ 。", "I like learning Chinese."),
    S("认识|rèn.shi 大家|dà.jiā 很|hěn 高兴|gāo.xìng ！", "Nice to meet you all!")]),
  D(30, "Your first chat", "第一次聊天", "Last day! Record all five lines as one voice message and send it to a friend.", [
    S("你好|nǐ.hǎo ！ 你|nǐ 叫|jiào 什么|shén.me 名字|míng.zi ？", "Hi! What's your name?"),
    S("我|wǒ 叫|jiào 小明|Xiǎo.míng 。 你|nǐ 呢|ne ？", "I'm Xiaoming. And you?"),
    S("我|wǒ 叫|jiào 玲|Líng ， 我|wǒ 在|zài 学习|xué.xí 汉语|Hàn.yǔ 。", "I'm Linh, I'm learning Chinese."),
    S("你|nǐ 的|de 汉语|Hàn.yǔ 很|hěn 好|hǎo ！", "Your Chinese is very good!"),
    S("谢谢|xiè.xie ！ 我们|wǒ.men 做|zuò 朋友|péng.you 吧|ba ！", "Thanks! Let's be friends!")]),
]
