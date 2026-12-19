# Business Chinese · 商务汉语 (HSK 1 → HSK 2)

A free, step-by-step course to **speak Chinese at work**, from the very first pinyin sound to a real conversation with a client.
Every sentence has **Chinese characters, colour-coded pinyin, English, and audio** (Chinese + English).

一个免费的商务汉语课程，从拼音开始，一步一步学会在工作中说中文。每句话都有**汉字、彩色拼音、英文和录音**（中文 + 英文），
所以**学英语的中国朋友**也可以用：隐藏汉字，看中文说英文，再听英文录音。

---

## What's inside · 内容

| Stage | Lessons | 内容 |
|---|---|---|
| **Everyday Chinese · start here** | 30 days × 5 short sentences (HSK 1 words only): hello, names, numbers, family, time, food, shopping, weather, phone, taxi, friends, HelloTalk… An image card for each day and an "I practised today" tracker | 每日汉语：30天，每天5句 |
| **Stage 1 · Pronunciation** | P1 Tones & tone changes · P2 All initials (7 groups) · P3 Finals & endings · P4 HelloTalk chat · P5 Pinyin chart | 声调、变调、声母、韵母、拼音表 |
| **Stage 2 · Business situations** | 1 Meeting people · 2 Company & job · 3 Numbers & contacts · 4 Time & appointments · 5 Phone calls · 6 Prices & buying · 7 Business meals · 8 Business trips · 9 At the office · 10 Review: first meeting with a client | 见面、公司、电话号码、约时间、打电话、价格、请客吃饭、出差、办公室、复习 |
| **HSK 2 · Stage 1** | Q1 Tone pairs (all 20 combinations) · Q2 Neutral tone, 儿 and rhythm | 双音节声调、轻声、儿化 |
| **HSK 2 · Stage 2** | 1 Introducing your company · 2 Making & changing appointments · 3 Finding the office · 4 Visiting a factory · 5 Placing an order · 6 Delivery & deadlines · 7 Comparing offers · 8 Airport & hotel · 9 Gifts, thanks & invitations · 10 Review: closing the deal | 介绍公司、改时间、问路、参观工厂、下订单、交货、比较价格、机场酒店、送礼、谈成生意 |

Each business unit follows the same steps: **words → sentence patterns → dialogue → pronunciation focus → business culture (EN + 中文) → practice**.

- Core words come from the **new HSK lists (CLEC syllabus released 15 Nov 2025)**: HSK 1 = 300 words, HSK 2 = 197 new words.
  Useful business words beyond the level (经理, 名片, 微信, 价格, 订单, 质量…) are marked **Business+**; in HSK 1, words that belong to HSK 2 are marked **HSK 2**.
- HSK 2 grammar: 比, 过, 着, 了, 还是, 从…到…, 快要…了, 虽然…但是…, 因为…所以….
- Pinyin colours: red = 1st tone, orange = 2nd, green = 3rd, blue = 4th, grey = neutral.
- Buttons at the top hide **拼音 / EN / 汉字** so you can test yourself, and 🐢 slows the audio down.
- `cards/` has 11 image cards (1080×1350) to post on **HelloTalk** Moments; `print/` has a printable PDF.

## How to use · 使用方法

**Online:** open the GitHub Pages link of this repository.
**Offline:** download the repository (Code → Download ZIP), unzip, and open `index.html` in a browser.

## Put it on GitHub Pages · 发布

1. Create a new public repository and upload all the files in this folder (keep the folder structure).
2. Settings → Pages → *Deploy from a branch* → `main` / `(root)` → Save.
3. After a minute the course is online at `https://<your-name>.github.io/<repo-name>/`.

## Edit the content · 修改内容

All lessons are written in three files: `src/content_daily.py` (30 days), `src/content_hsk1.py` and `src/content_hsk2.py`. Daily image cards: `python3 src/make_daily_cards.py`. A sentence looks like this:

```python
S("我|wǒ 在|zài 公司|gōng.sī 工作|gōng.zuò 。", "I work at a company.")
```

Then rebuild (Python 3, no extra packages) and create any missing audio (macOS):

```bash
python3 src/build.py
python3 src/make_audio.py
./src/make_pdf.sh        # optional: printable PDFs
```

`build.py` also checks every word against the official word lists (`src/hsk1_words.txt`, `src/hsk2_words.txt`) and warns about any word that is not on them and not declared as an extra word.

## About the audio · 关于录音

The audio is **computer-generated** (macOS voices *Tingting* for Chinese and *Samantha* for English), so it is a guide, not a native
teacher. Tones of single characters can sound flat. Always check with a native speaker — that is what HelloTalk is for!
Better recordings are welcome: replace any file in `audio/` with a human recording of the same sentence (same file name);
`make_audio.py` never overwrites existing files.

录音是电脑合成的，只作参考。欢迎用真人录音替换 `audio/` 里的文件（文件名不变）。

## Sources · 参考

- CLEC, *HSK Test Syllabus* (中文水平考试 HSK 考试大纲), released 15 November 2025 — new HSK 1 word list (300 words); first official new HSK 1-6 tests from 13 December 2026.
- Word lists as published at hsklord.com/dictionary/hsk/1 and /hsk/2 (follow the 2025 syllabus).
- Topic order inspired by common beginner Business Chinese courses (greetings → business cards → phone calls → prices → meals → travel).

## License · 许可

Content: **CC BY-NC-SA 4.0** — free to share and adapt for non-commercial learning, with credit, under the same license.
See `LICENSE`.

---

*Tiếng Việt:* Khoá học tiếng Trung thương mại miễn phí, từ phát âm pinyin đến hội thoại với khách hàng, mỗi câu có chữ Hán, pinyin tô màu theo thanh điệu, tiếng Anh và file phát âm.
