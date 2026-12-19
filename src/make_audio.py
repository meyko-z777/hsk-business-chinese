#!/usr/bin/env python3
"""Create the MP3 files listed in audio/manifest.json (macOS only: uses `say` + `lame`).
Chinese voice: Tingting (zh_CN). English voice: Samantha (en_US). Existing files are skipped,
so you can replace any file with a real human recording and it will be kept."""
import json, subprocess, sys, tempfile
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor

ROOT = Path(__file__).resolve().parent.parent
VOICES = {"zh": ("Tingting", 165), "en": ("Samantha", 170)}
manifest = json.loads((ROOT / "audio/manifest.json").read_text(encoding="utf-8"))

def make(item):
    rel, info = item
    out = ROOT / rel
    if out.exists(): return 0
    out.parent.mkdir(parents=True, exist_ok=True)
    voice, wpm = VOICES[info["lang"]]
    with tempfile.TemporaryDirectory() as d:
        wav = Path(d) / "a.wav"
        subprocess.run(["say", "-v", voice, "-r", str(wpm), "--file-format=WAVE", "--data-format=LEI16@22050",
                        "-o", str(wav), info["text"]], check=True)
        subprocess.run(["lame", "--quiet", "-m", "m", "-b", "48", str(wav), str(out)], check=True)
    return 1

with ThreadPoolExecutor(6) as ex:
    made = sum(ex.map(make, manifest.items()))
# remove MP3s no longer used by any page
used = set(manifest)
stale = [p for p in (ROOT / "audio").rglob("*.mp3") if str(p.relative_to(ROOT)) not in used]
for p in stale: p.unlink()
print(f"made {made}, total {len(manifest)}, removed {len(stale)} unused")
