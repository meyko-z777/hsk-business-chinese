#!/usr/bin/env python3
"""Build the static site from content_hsk1.py.

    python3 src/build.py          # writes HTML pages + audio/manifest.json, checks vocabulary
    python3 src/make_audio.py     # creates missing MP3 files listed in the manifest (macOS)
"""
import hashlib, html, json, re, sys
from pathlib import Path

SRC = Path(__file__).resolve().parent
ROOT = SRC.parent
sys.path.insert(0, str(SRC))
import content_hsk1, content_hsk2, content_daily

def _words(name): return set((SRC / name).read_text(encoding="utf-8").strip().split(","))
HSK1 = _words("hsk1_words.txt")
HSK2 = _words("hsk2_words.txt")

# Current level being built (set in main): content module, allowed words, page order.
C = content_hsk1
LV = {"key": "hsk1", "label": "HSK 1"}
ALLOWED = HSK1
ORDER = []
NUM_CHARS = set("零一二三四五六七八九十百千两")
PUNCT = {"，": ",", "。": ".", "？": "?", "！": "!", "……": "…", "、": ","}
TONES = {**{c: 1 for c in "āēīōūǖ"}, **{c: 2 for c in "áéíóúǘ"}, **{c: 3 for c in "ǎěǐǒǔǚ"}, **{c: 4 for c in "àèìòùǜ"}}

manifest = {}          # audio file -> {"text":..., "lang":...}
warnings = []
used_extras = {}       # unit id -> set of extra words


# ------------------------------------------------------------------ helpers
def esc(s): return html.escape(s, quote=True)

def tone(syl):
    for ch in syl:
        if ch in TONES: return TONES[ch]
    return 0

def plain(syl):
    import unicodedata
    s = unicodedata.normalize("NFD", syl).replace("u\u0308", "ü")
    s = re.sub(r"u([\u0300-\u036f]*)\u0308", "ü", s)
    return re.sub(r"[\u0300-\u036f]", "", s).lower()

def parse(zh):
    """'你好|nǐ.hǎo ！' -> [('你好', ['nǐ','hǎo']), ('！', None)]"""
    out = []
    for tok in zh.split():
        if "|" in tok:
            hz, py = tok.split("|")
            syls = py.split(".")
            if len(syls) != len(hz):
                warnings.append(f"syllable count mismatch: {tok}")
            out.append((hz, syls))
        else:
            out.append((tok, None))
    return out

def segmentable(word):
    """True if the word can be cut into HSK 1 words (e.g. 什么时候 = 什么 + 时候)."""
    if not word: return True
    for i in range(len(word), 0, -1):
        if word[:i] in ALLOWED and segmentable(word[i:]): return True
    return False

def check_word(hz, unit_id):
    if hz in ALLOWED or hz in C.NAMES or set(hz) <= NUM_CHARS or segmentable(hz):
        return
    if hz in C.EXTRA_WORDS:
        used_extras.setdefault(f"{LV['key']}/{unit_id}", set()).add(hz)
        return
    warnings.append(f"[{LV['key']}/{unit_id}] not in {LV['label']} and not declared: {hz}")

def zh_text(tokens, for_audio=False):
    parts = []
    for hz, syls in tokens:
        if hz.startswith("____"):
            parts.append("，" if for_audio else "____")
        elif for_audio and syls:
            # phone-number 一 = yāo: TTS needs the character 幺 to say it right
            parts.append("".join("幺" if (c == "一" and s == "yāo") else c for c, s in zip(hz, syls)))
        else:
            parts.append(hz)
    return "".join(parts)

def pinyin_line(tokens):
    words = []
    for hz, syls in tokens:
        if syls is None:
            if hz.startswith("____"): words.append("____")
            elif words: words[-1] += PUNCT.get(hz, hz)
            continue
        # word groups written as two pinyin words: 你好 → nǐ hǎo, 打电话 → dǎ diànhuà
        split_at = {"你好": {1}, "您好": {1}, "打电话": {1}, "没问题": {1}, "不好意思": {1, 2}, "有意思": {1}}.get(hz, set())
        w = syls[0]
        for k, s in enumerate(syls[1:], start=1):
            if k in split_at: w += " " + s; continue
            w += ("'" + s) if s[:1] in "aoeāáǎàōóǒòēéěè" else s
        words.append(w)
    line = " ".join(words)
    return re.sub(r"(^|[.?!…] )(\w)", lambda m: m.group(1) + m.group(2).upper(), line)

def audio(text, lang):
    text = text.strip()
    if not text or not re.search(r"\w", text): return ""
    name = hashlib.md5(f"{lang}:{text}".encode()).hexdigest()[:12]
    f = f"audio/{lang}/{name}.mp3"
    manifest[f] = {"text": text, "lang": lang}
    return f

def ruby(tokens, focus=None):
    rx = re.compile(focus) if focus else None
    out = []
    for hz, syls in tokens:
        if syls is None:
            cls = "blank" if hz.startswith("____") else "punct"
            span = f'<span class="ch {cls}"><span class="py">&nbsp;</span><span class="hz">{esc(hz)}</span></span>'
            if cls == "punct" and out:   # keep punctuation on the same line as the character before it
                out[-1] = f'<span class="grp">{out[-1]}{span}</span>'
            else:
                out.append(span)
            continue
        for c, s in zip(hz, syls):
            f = " focus" if rx and rx.search(plain(s)) else ""
            out.append(f'<span class="ch{f}"><span class="py t{tone(s)}">{esc(s)}</span><span class="hz">{esc(c)}</span></span>')
    return "".join(out)

def sentence(s, unit_id, prefix="", focus=None, tag="div", practice=False):
    tokens = parse(s["zh"])
    for hz, syls in tokens:
        if syls: check_word(hz, unit_id)
    a_zh = audio(zh_text(tokens, True), "zh")
    a_en = audio(s["en"].replace("____", "…"), "en")
    note = f'<div class="note">{esc(s["note"])}</div>' if s.get("note") else ""
    cls = "sent practice" if practice else "sent"
    zh_block = f'''<div class="zh-wrap"><div class="zh" lang="zh-CN">{ruby(tokens, focus)}</div>
      <div class="pyline">{esc(pinyin_line(tokens))}</div></div>'''
    en_block = f'<div class="en" lang="en">{esc(s["en"])}</div>'
    body = (en_block + f'<details class="answer"><summary>Show answer · 看答案</summary>{zh_block}</details>') if practice \
        else (zh_block + en_block)
    return f'''<{tag} class="{cls}">{prefix}
    <div class="sbody">{body}{note}</div>
    <div class="btns"><button class="play" data-src="{a_zh}" title="Chinese audio">▶ 中</button><button class="play en" data-src="{a_en}" title="English audio">▶ EN</button></div>
  </{tag}>'''

def word_row(hz, py, en, extra=False):
    syls = re.split(r"[. ]", py)
    tokens = [(hz, syls)]
    shown = " ".join(pinyin_line([("x", c.split("."))]) for c in py.split(" "))
    if not py[0].isupper(): shown = shown.lower()
    a = audio(hz, "zh"); ae = audio(en, "en")
    tag = ""
    if extra:
        tag = '<span class="tag hsk2">HSK 2</span>' if (LV["key"] == "hsk1" and hz in HSK2) else '<span class="tag">Business+</span>'
    return f'''<tr><td class="w-zh"><div class="zh" lang="zh-CN">{ruby(tokens)}</div></td><td class="w-py">{esc(shown)}</td>
      <td class="w-en">{esc(en)} {tag}</td><td><div class="btns row"><button class="play" data-src="{a}">▶ 中</button><button class="play en" data-src="{ae}">▶ EN</button></div></td></tr>'''

LEGEND = '''<div class="legend"><span class="t1">● 1st tone</span><span class="t2">● 2nd</span><span class="t3">● 3rd</span><span class="t4">● 4th</span><span class="t0">● neutral</span></div>'''

def page(title, body, depth=1, active=""):
    up = "../" * depth
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)} · Business Chinese HSK</title>
<link rel="stylesheet" href="{up}assets/style.css">
</head>
<body>
<header class="bar">
  <a class="brand" href="{up}index.html">商务汉语 <span>Business Chinese</span></a>
  <nav><a href="{up}daily/index.html"{' class="on"' if active=="daily" else ""}>每日 Daily</a><a href="{up}hsk1/index.html"{' class="on"' if active=="hsk1" else ""}>HSK 1</a><a href="{up}hsk2/index.html"{' class="on"' if active=="hsk2" else ""}>HSK 2</a></nav>
  <div class="tools">
    <button data-toggle="hide-py" title="Hide / show pinyin">拼音</button>
    <button data-toggle="hide-en" title="Hide / show English">EN</button>
    <button data-toggle="hide-zh" title="Hide / show Chinese characters">汉字</button>
    <button data-toggle="slow" title="Slow audio">🐢 0.7×</button>
  </div>
</header>
<main>
{body}
</main>
<footer>Everyday Chinese · Business Chinese HSK 1 → HSK 2 · free to share for learning (CC BY-NC-SA 4.0) · audio is computer-generated, ask a native speaker to check you.</footer>
<script src="{up}assets/app.js"></script>
</body>
</html>
'''

def nav_prev_next(items, i):
    prev = f'<a href="{items[i-1][0]}.html">← {esc(items[i-1][1])}</a>' if i > 0 else "<span></span>"
    nxt = f'<a href="{items[i+1][0]}.html">{esc(items[i+1][1])} →</a>' if i + 1 < len(items) else '<a href="index.html">Course map ↑</a>'
    return f'<nav class="pn">{prev}{nxt}</nav>'

# ------------------------------------------------------------------ pages

def build_pinyin_lesson(L, idx):
    b = [f'<p class="crumb"><a href="index.html">{LV["label"]}</a> · Stage 1 · Pronunciation</p>',
         f'<h1><small>{L["num"]}</small> {esc(L["title"])} <span class="zh-title">{L["title_zh"]}</span></h1>',
         f'<p class="lead">{L["intro"]}</p>', LEGEND]
    if "drills" in L:
        b.append('<h2>Tone drills · 声调练习 <small>tap each syllable</small></h2><div class="drills">')
        for row in L["drills"]:
            label, row = row if isinstance(row, tuple) else ("", row)
            cells = []
            for ch, py in row:
                syls = py.split(".")
                pys = "".join(f'<b class="t{tone(x)}">{x}</b>' for x in syls)
                cells.append(f'<button class="play syl" data-src="{audio(ch, "zh")}"><span class="pys">{pys}</span><span lang="zh-CN">{ch}</span></button>')
            lab = f'<span class="dlabel">{esc(label)}</span>' if label else ""
            b.append(f'<div class="drill">{lab}{"".join(cells)}</div>')
        b.append('</div><h2>Tone change rules · 变调</h2><ul class="rules">' + "".join(f"<li>{r}</li>" for r in L["rules"]) + "</ul>")
    if "groups" in L:
        for g in L["groups"]:
            b.append(f'<section class="group"><h2>{esc(g["title"])}</h2><p class="tip">{g["tip"]}</p><ol class="list">')
            b += [sentence(s, L["id"], focus=g["focus"], tag="li") for s in g["sentences"]]
            b.append("</ol></section>")
    if "sentences" in L:
        b.append('<h2>Practice sentences · 练习句子</h2><ol class="list">')
        b += [sentence(s, L["id"], focus=L.get("focus"), tag="li") for s in L["sentences"]]
        b.append("</ol>")
    if "dialogue" in L:
        b.append('<button class="playall">▶ Play the whole dialogue</button><div class="dialogue">')
        b += [sentence(s, L["id"], prefix=f'<span class="who who-{w}">{w}</span>') for w, s in L["dialogue"]]
        b.append("</div>")
    b.append(nav_prev_next(ORDER, idx))
    return page(f'{L["num"]} {L["title"]}', "\n".join(b), active=LV["key"])

def build_chart(idx):
    b = [f'<p class="crumb"><a href="index.html">{LV["label"]}</a> · Stage 1 · Pronunciation</p>',
         '<h1><small>P5</small> Pinyin chart <span class="zh-title">拼音表</span></h1>',
         '<p class="lead">Every pinyin sound with one example. Tap to listen, then repeat out loud. '
         'Initials in the same colour band are pronounced in the same place in the mouth.</p>',
         '<h2>Initials · 声母 (23)</h2><div class="chart">']
    for ini, ch, py, en in C.INITIALS:
        b.append(f'<button class="play cell" data-src="{audio(ch, "zh")}"><i>{ini}</i><b class="t{tone(py)}">{py}</b><span lang="zh-CN">{ch}</span><em>{esc(en)}</em></button>')
    b.append("</div>")
    for name, rows in C.FINALS:
        b.append(f'<h2>Finals · 韵母: {name}</h2><div class="chart">')
        for fin, ch, py in rows:
            b.append(f'<button class="play cell" data-src="{audio(ch, "zh")}"><i>{fin}</i><b class="t{tone(py)}">{py}</b><span lang="zh-CN">{ch}</span></button>')
        b.append("</div>")
    b.append('''<h2>Spelling rules · 拼写规则</h2><ul class="rules">
      <li>After <b>j q x y</b>, ü is written <b>u</b>: qù, xué, yǔ. After n and l the dots stay: nǚ, lǜ.</li>
      <li><b>iou, uei, uen</b> are shortened after an initial: jiǔ, guì, wèn → (l)ùn.</li>
      <li>Syllables starting with i, u, ü with no initial are written with <b>y / w</b>: yī, wǔ, yuán.</li>
      <li>The tone mark sits on a, o or e first; in <b>iu / ui</b> it sits on the second letter: jiǔ, guì.</li>
      <li>An apostrophe separates syllables that start with a, o, e: nǚ'ér, Xī'ān.</li>
    </ul>''')
    b.append(nav_prev_next(ORDER, idx))
    return page("Pinyin chart", "\n".join(b), active=LV["key"])

def build_unit(U, idx):
    uid = U["id"]
    b = [f'<p class="crumb"><a href="index.html">{LV["label"]}</a> · Stage 2 · Business Chinese</p>',
         f'<h1><small>Unit {U["num"]}</small> {esc(U["title"])} <span class="zh-title">{U["title_zh"]}</span></h1>',
         '<div class="goals"><b>You will be able to · 学完以后你能：</b><ul>' + "".join(f"<li>{esc(g)}</li>" for g in U["goals"]) + "</ul></div>",
         LEGEND]
    # build dialogue/patterns first so we know which extras are used
    pat_html = []
    for p in U["patterns"]:
        pat_html.append(f'<div class="pattern"><h3>{esc(p["p"])}</h3><p>{p["en"]}</p>' +
                        "".join(sentence(s, uid) for s in p["ex"]) + "</div>")
    dl = [sentence(s, uid, prefix=f'<span class="who who-{w}">{w}</span>') for w, s in U["dialogue"]["lines"]]
    pr = [sentence(s, uid) for s in (U["pron"]["items"] if U["pron"] else [])]
    pc = [sentence(s, uid, prefix=f'<span class="qn">{i+1}</span>', practice=True) for i, s in enumerate(U["practice"])]
    extras = list(dict.fromkeys(U["extras"] + sorted(used_extras.get(f"{LV['key']}/{uid}", set()) - set(U["extras"]))))

    step = 1
    if U["words"] or extras:
        b.append(f'<h2><span class="step">{step}</span> Words · 生词</h2><table class="words">')
        b += [word_row(hz, py, en) for hz, py, en in U["words"]]
        b += [word_row(hz, C.EXTRA_WORDS[hz][0], C.EXTRA_WORDS[hz][1], extra=True) for hz in extras]
        b.append('</table><p class="small"><span class="tag">Business+</span> = useful business word, not on the {LV["label"]} list (you will meet it again later).</p>')
        step += 1
    if pat_html:
        b.append(f'<h2><span class="step">{step}</span> Sentence patterns · 句型</h2>' + "".join(pat_html)); step += 1
    b.append(f'<h2><span class="step">{step}</span> Dialogue · 对话 <small>{esc(U["dialogue"]["scene"])}</small></h2>'
             '<button class="playall">▶ Play the whole dialogue</button><div class="dialogue">' + "".join(dl) + "</div>"); step += 1
    if U["pron"]:
        b.append(f'<h2><span class="step">{step}</span> Pronunciation focus · 发音重点: {esc(U["pron"]["title"])}</h2>'
                 f'<p class="tip">{U["pron"]["text"]}</p>' + "".join(pr)); step += 1
    en_c, zh_c = U["culture"]
    b.append(f'<h2><span class="step">{step}</span> Business culture · 商务文化</h2><div class="culture"><p lang="en">{en_c}</p><p lang="zh-CN">{zh_c}</p></div>'); step += 1
    b.append(f'<h2><span class="step">{step}</span> Your turn · 练习</h2><p class="small">Say it in Chinese first, then open the answer and listen. '
             'Chinese speakers: hide 汉字 and say it in English. · 中文母语者：隐藏汉字，用英语说。</p>' + "".join(pc))
    b.append(f'''<div class="hellotalk"><b>HelloTalk task · 语伴练习</b><br>Record the dialogue as a voice message, post it in Moments with
      <i>“{LV["label"]} Business Chinese - please correct my pronunciation”</i>, and ask a partner to read the other role.</div>''')
    b.append(nav_prev_next(ORDER, idx))
    return page(f'Unit {U["num"]} {U["title"]}', "\n".join(b), active=LV["key"])

def level_order():
    order = [(l["id"], f'{l["num"]} {l["title"]}') for l in C.PINYIN_LESSONS]
    if LV["key"] == "hsk1": order.append(("chart", "Pinyin chart"))
    return order + [(u["id"], f'Unit {u["num"]} {u["title"]}') for u in C.UNITS]

def build_level_index():
    rows = [f'<a class="lesson" href="{l["id"]}.html"><b>{l["num"]}</b><span>{esc(l["title"])}<br><small>{l["title_zh"]}</small></span></a>' for l in C.PINYIN_LESSONS]
    if LV["key"] == "hsk1":
        rows.append('<a class="lesson" href="chart.html"><b>P5</b><span>Pinyin chart<br><small>拼音表</small></span></a>')
        title_zh, lead, s1 = "商务汉语一级", ("Two stages, from the very first sound to your first real business conversation. Work through them in order. "
            "All core words come from the <b>new HSK 1 list (300 words, 2025 syllabus)</b>; useful extra business words are marked "
            '<span class="tag">Business+</span>, and words you will officially learn in HSK 2 are marked <span class="tag hsk2">HSK 2</span>.'), \
            "Tones, every initial and final, with everyday and business sentences."
    else:
        title_zh, lead, s1 = C.LEVEL["title_zh"], C.LEVEL["lead"], "Tone pairs, neutral tone, 儿 and sentence rhythm."
    units = "".join(f'<a class="lesson unit" href="{u["id"]}.html"><b>{u["num"]}</b><span>{esc(u["title"])}<br><small>{u["title_zh"]}</small></span></a>' for u in C.UNITS)
    pdf = f"../print/{LV['label'].replace(' ', '')}-business-chinese.pdf"
    extras = f'''<a class="lesson" href="words.html"><b>词</b><span>All course words<br><small>生词表</small></span></a>
<a class="lesson" href="{pdf}"><b>PDF</b><span>Whole course (print)<br><small>打印版</small></span></a>'''
    if LV["key"] == "hsk1":
        extras += '''<a class="lesson" href="../print/HSK1-pinyin-cards.pdf"><b>PDF</b><span>Pinyin cards (print)<br><small>打印卡片</small></span></a>
<a class="lesson" href="../cards/HSK1-pinyin-01.png"><b>PNG</b><span>HelloTalk image cards<br><small>图片卡片</small></span></a>'''
    nxt = '<p><a class="cta" href="../hsk2/index.html">Finished? Go on to HSK 2 →</a></p>' if LV["key"] == "hsk1" else '<p><a class="cta" href="../hsk1/index.html">← Review HSK 1</a></p>'
    body = f'''<h1>{LV["label"]} · Business Chinese <span class="zh-title">{title_zh}</span></h1>
<p class="lead">{lead}</p>
<h2><span class="step">1</span> Stage 1 · Pronunciation · 发音</h2><p>{s1}</p>
<div class="lessons">{"".join(rows)}</div>
<h2><span class="step">2</span> Stage 2 · Business situations · 商务场景</h2><p>Each unit: words → patterns → dialogue → pronunciation → business culture → practice. One unit a day is a good pace.</p>
<div class="lessons">{units}</div>
<h2><span class="step">3</span> Extras</h2>
<div class="lessons">{extras}</div>
{nxt}'''
    return page(LV["label"], body, active=LV["key"])

def build_words():
    b = [f'<h1>{LV["label"]} course words <span class="zh-title">生词表</span></h1>', LEGEND, '<table class="words">']
    for U in C.UNITS:
        if not U["words"]: continue
        b.append(f'<tr class="sep"><th colspan="4">Unit {U["num"]} · {esc(U["title"])} {U["title_zh"]}</th></tr>')
        b += [word_row(hz, py, en) for hz, py, en in U["words"]]
    used = sorted({w for U in C.UNITS for w in U["extras"]} | set().union(*[used_extras.get(f"{LV['key']}/{U['id']}", set()) for U in C.UNITS]))
    b.append(f'<tr class="sep"><th colspan="4">Extra words used in {LV["label"]} (beyond the official list)</th></tr>')
    b += [word_row(hz, *C.EXTRA_WORDS[hz], extra=True) for hz in used if hz in C.EXTRA_WORDS]
    b.append("</table>")
    return page("Course words", "\n".join(b), active=LV["key"])

def build_home():
    body = '''<section class="hero">
<p class="kicker">Free course · 免费课程</p>
<h1>Business Chinese<br><span>商务汉语 · from zero</span></h1>
<p class="lead">Learn to speak Chinese for work, step by step: first every pinyin sound, then real business situations —
meeting clients, phone calls, prices, orders, factory visits, deliveries and business trips. Every sentence has <b>Chinese characters, colour-coded pinyin,
English and audio</b>.</p>
<p class="lead" lang="zh-CN">也适合学英语的中国朋友：每句话都有英文和英文录音。可以隐藏汉字，用英语练习。</p>
<a class="cta" href="daily/index.html">New to Chinese? Start with 5 sentences a day →</a>
</section>
<div class="levels">
  <a class="level easy" href="daily/index.html"><b>每日 Daily</b><span>Easiest start · 最容易</span><p>Everyday Chinese: 30 days × 5 short sentences, with audio and an image card for HelloTalk</p></a>
  <a class="level" href="hsk1/index.html"><b>HSK 1</b><span>Ready · 已完成</span><p>Pinyin from zero + 10 business units: meeting people, phone calls, prices, meals, trips</p></a>
  <a class="level" href="hsk2/index.html"><b>HSK 2</b><span>Ready · 已完成</span><p>Tone pairs + 10 business units: appointments, factory visits, orders, delivery, comparing offers, gifts</p></a>
</div>
<h2>How to use · 使用方法</h2>
<ol class="rules">
<li>Go in order: Everyday Chinese (30 days) → HSK 1 → HSK 2. A little every day beats a lot once a week.</li>
<li>Tap <b>▶ 中</b> to hear Chinese, <b>▶ EN</b> for English. <b>🐢</b> slows the audio down.</li>
<li>Use the buttons at the top to hide <b>拼音</b>, <b>EN</b> or <b>汉字</b> and test yourself.</li>
<li>Pinyin colours show the tone: <span class="t1">red 1st</span> · <span class="t2">orange 2nd</span> · <span class="t3">green 3rd</span> · <span class="t4">blue 4th</span> · <span class="t0">grey neutral</span>.</li>
<li>Practise with a native speaker on HelloTalk: send voice messages and ask for corrections.</li>
</ol>'''
    return page("Home", body, depth=0)


# ------------------------------------------------------------------ everyday Chinese (30 days)

def build_day(Dy, i, days):
    sents = "".join(sentence(s, Dy["id"], prefix=f'<span class="num">{k+1}</span>') for k, s in enumerate(Dy["sentences"]))
    body = f'''<p class="crumb"><a href="index.html">Everyday Chinese</a> · Day {Dy["num"]} / 30</p>
<p class="kicker">Day {Dy["num"]} · 第{Dy["num"]}天</p>
<h1>{esc(Dy["title"])} <span class="zh-title">{Dy["title_zh"]}</span></h1>
{LEGEND}
<div class="soundtip"><b>Sound of the day</b> {Dy["sound"]}</div>
<button class="playall">▶ Play all 5 sentences</button><div class="dialogue daily">{sents}</div>
<div class="hellotalk"><b>Today on HelloTalk</b> (about 10 minutes)
<ol><li>Tap 🐢 and listen to each sentence twice.</li><li>Say it out loud 3 times, then hide the pinyin (拼音) and try again.</li>
<li>Send sentence {min(5, Dy["num"] % 5 + 1)} as a <b>voice message</b> and ask: <i>“Is my pronunciation OK? 我说的对吗？”</i></li></ol></div>
<p class="donebox"><button class="done" data-day="{Dy["id"]}">✓ I practised today</button>
<a class="cardlink" href="../cards/daily-{Dy["num"]:02d}.png">🖼 Image card for HelloTalk</a></p>
{nav_prev_next(days, i)}'''
    return page(f'Day {Dy["num"]} {Dy["title"]}', body, active="daily")

def build_daily_index():
    tiles = "".join(f'<a class="lesson day" data-day="{d["id"]}" href="{d["id"]}.html"><b>{d["num"]}</b><span>{esc(d["title"])}<br><small>{d["title_zh"]}</small></span></a>' for d in C.DAYS)
    body = f'''<h1>Everyday Chinese <span class="zh-title">每日汉语 · 30 days</span></h1>
<p class="lead"><b>5 short sentences a day, for 30 days.</b> No grammar tables, no long exercises: listen, repeat, and send one voice message on HelloTalk.
Every word is from the HSK 1 list, so after 30 days you have also covered a big part of HSK 1.</p>
<p class="lead" lang="zh-CN">每天五句，三十天。也适合学英语的中国朋友：每句话都有英文和英文录音。</p>
<div class="progress"><div class="bar"><i style="width:0"></i></div><span><b class="count">0</b> / 30 days done</span></div>
<div class="lessons days">{tiles}</div>
<h2>When you finish</h2>
<p>Go on to <a href="../hsk1/index.html">HSK 1</a> (pinyin in depth + work situations), then <a href="../hsk2/index.html">HSK 2</a>.</p>'''
    return page("Everyday Chinese", body, active="daily")

def build_daily():
    global C, LV, ALLOWED
    C, LV, ALLOWED = content_daily, {"key": "daily", "label": "Everyday Chinese"}, HSK1
    days = [(d["id"], f'Day {d["num"]} {d["title"]}') for d in C.DAYS]
    out = {f'daily/{d["id"]}.html': build_day(d, i, days) for i, d in enumerate(C.DAYS)}
    out["daily/index.html"] = build_daily_index()
    return out

def build_level(key):
    global C, LV, ALLOWED, ORDER
    C = content_hsk1 if key == "hsk1" else content_hsk2
    LV = {"key": key, "label": "HSK 1" if key == "hsk1" else "HSK 2"}
    ALLOWED = HSK1 if key == "hsk1" else HSK1 | HSK2
    ORDER = level_order()
    out = {}
    for i, L in enumerate(C.PINYIN_LESSONS):
        out[f'{key}/{L["id"]}.html'] = build_pinyin_lesson(L, i)
    first_unit = len(C.PINYIN_LESSONS)
    if key == "hsk1":
        out["hsk1/chart.html"] = build_chart(first_unit); first_unit += 1
    for _ in range(2):   # twice, so extras found in dialogues appear in the word table
        for j, U in enumerate(C.UNITS):
            out[f'{key}/{U["id"]}.html'] = build_unit(U, first_unit + j)
    out[f"{key}/index.html"] = build_level_index()
    out[f"{key}/words.html"] = build_words()
    return out

def main():
    out = build_daily()
    out.update(build_level("hsk1"))
    out.update(build_level("hsk2"))
    out["index.html"] = build_home()
    for rel, text in out.items():
        p = ROOT / rel; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(text, encoding="utf-8")
    (ROOT / "audio").mkdir(exist_ok=True)
    (ROOT / "audio/manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=1), encoding="utf-8")
    for w in sorted(set(warnings)): print("WARNING", w)
    print(f"{len(out)} pages, {len(manifest)} audio clips, {len(set(warnings))} warnings")

if __name__ == "__main__":
    main()
