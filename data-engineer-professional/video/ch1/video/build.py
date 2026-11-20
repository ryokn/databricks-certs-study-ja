#!/usr/bin/env python3
"""DEP 第1章サンプル動画のビルド（ローカルのみ。公開・アップロードはしない）。
TTS → フレーム → 組み立て → BGMミックス → chapters.txt
  python3 build.py [--slides-only] [--tts-only] [--skip-bgm]
"""
from pathlib import Path
import argparse, json, sys, shutil
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'kit'))
from tools.render import run  # noqa
from tools.mix_bgm import mix  # noqa
from tools.write_chapters import write_chapters  # noqa

VOICE = 'dep-pro-ch1-sample-voice.mp4'
FINAL = 'dep-pro-ch1-sample.mp4'
ap = argparse.ArgumentParser()
ap.add_argument('--slides-only', action='store_true')
ap.add_argument('--tts-only', action='store_true')
ap.add_argument('--skip-bgm', action='store_true')
a = ap.parse_args()
tl, t = run(HERE, slides_only=a.slides_only, tts_only=a.tts_only, out_voice=VOICE)
if not (a.slides_only or a.tts_only):
    if a.skip_bgm:
        shutil.copy2(HERE / VOICE, HERE / FINAL)
    else:
        mix(HERE, voice_mp4=VOICE, out_mp4=FINAL)
    write_chapters(HERE)
    print('DONE', HERE / FINAL, f'~{t+4:.1f}s')
