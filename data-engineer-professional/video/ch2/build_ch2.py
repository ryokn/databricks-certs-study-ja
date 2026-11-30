#!/usr/bin/env python3
"""第2章 通し版（ローカルのみ・公開しない）。出力: dep-pro-ch2.mp4, chapters_ch2.txt
  python3 build_ch2.py [--slides-only]"""
from pathlib import Path
import sys, shutil
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'kit'))
from tools.render import run, parse  # noqa
from tools.mix_bgm import mix  # noqa
EP = HERE / 'ch2'
so = '--slides-only' in sys.argv
tl, t = run(EP, slides_only=so, out_voice='dep-pro-ch2-voice.mp4')
if so: sys.exit()
mix(EP, voice_mp4='dep-pro-ch2-voice.mp4', out_mp4='dep-pro-ch2.mp4')
shutil.move(str(EP / 'dep-pro-ch2.mp4'), str(HERE / 'dep-pro-ch2.mp4'))
titles = {'2-1':'Unity Catalog managed tables','2-2':'Deletion vectors・Liquid Clustering等','2-3':'Data skippingとfile pruning',
          '2-4':'CDFでStreaming Tableの制限と遅延に対処','2-5':'Query Profile'}
slides = parse(str(EP / 'script.md')); seen = []; lines = []
for e in tl:
    sec = slides[e['slide']-1]['secno']
    if sec not in seen:
        seen.append(sec); s = int(e['start']); lines.append(f"{s//60}:{s%60:02d} {sec} {titles[sec]}")
(HERE / 'chapters_ch2.txt').write_text('\n'.join(lines) + '\n', encoding='utf-8')
print('\n'.join(lines)); print('DONE', HERE / 'dep-pro-ch2.mp4', f'~{t+4:.1f}s')
