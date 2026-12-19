"""30 image cards (1080x1350 PNG) for Everyday Chinese, one per day, for posting on HelloTalk.
Uses the card style of src/cards.html and Google Chrome (headless). Run from the repository root."""
import html, re, subprocess, tempfile
from pathlib import Path
import build, content_daily as C

ROOT = Path(__file__).resolve().parent.parent
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
css = re.search(r"<style>(.*?)</style>", (ROOT / "src/cards.html").read_text(encoding="utf-8"), re.S).group(1)
css += ".card .list { gap: 8px; } .num { margin-top: 30px; }"
ACCENTS = ["#c8382c", "#2a5fd0", "#1e9a4b", "#e08a00", "#7b3fb3"]
LEGEND = '<div class="legend"><span class="t1">● 1st</span><span class="t2">● 2nd</span><span class="t3">● 3rd</span><span class="t4">● 4th</span><span class="t0">● neutral</span></div>'

def chars(zh):
    out = ""
    for hz, syls in build.parse(zh):
        if not syls:
            out += f'<span class="ch punct"><span class="py">&nbsp;</span><span class="hz">{hz}</span></span>'; continue
        for c, s in zip(hz, syls):
            out += f'<span class="ch"><span class="py t{build.tone(s)}">{s}</span><span class="hz">{c}</span></span>'
    return out

def card(d):
    rows = "".join(f'''<div class="row"><div class="num">{k+1}</div><div><div class="zh">{chars(s["zh"])}</div>
      <div class="en">{html.escape(s["en"])}</div>{f'<div class="note">{html.escape(s["note"])}</div>' if s.get("note") else ""}</div></div>'''
                   for k, s in enumerate(d["sentences"]))
    return f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>{css}</style></head><body>
<section class="card" style="--accent:{ACCENTS[(d["num"] - 1) // 7 % 5]}">
<div class="top"><span><b>Everyday Chinese</b> · 每日汉语</span><span>Day {d["num"]} / 30</span></div>
<h1>{html.escape(d["title"])} <span class="hz-small" style="color:#8a8478">{d["title_zh"]}</span></h1>
<div class="tip">🔊 {d["sound"]}</div>
<div class="list">{rows}</div>
<div class="foot"><span>Audio: meyko-z777.github.io/hsk-business-chinese</span>{LEGEND}</div>
</section></body></html>'''

with tempfile.TemporaryDirectory() as tmp:
    for d in C.DAYS:
        f = Path(tmp) / f'{d["id"]}.html'; f.write_text(card(d), encoding="utf-8")
        out = ROOT / f'cards/daily-{d["num"]:02d}.png'
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--window-size=1080,1350",
                        "--force-device-scale-factor=1", f"--screenshot={out}", f.as_uri()], check=True, capture_output=True)
print(len(C.DAYS), "cards")
