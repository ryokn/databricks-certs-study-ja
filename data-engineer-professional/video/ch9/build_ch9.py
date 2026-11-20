#!/usr/bin/env python3
"""第9章 通し版（ローカルのみ・公開しない）。出力: dep-pro-ch9.mp4, chapters_ch9.txt
  python3 build_ch9.py [--slides-only]

後の章（10、付録A.4〜A.12）は、このディレクトリをコピーして
  - build_chN.py / chN/script.md / 出力ファイル名 / titles を差し替える
  - kit はそのまま使う（第0〜10章と付録Aの章ラベル、第10章の章番号正規表現済み）
  - スライドタイトルは「第N章　…」または「付録A　…」、節番号は @sec:
第0〜8章の完成フォルダには手を付けない。
"""
from pathlib import Path
import sys, shutil
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'kit'))
from tools.render import run, parse  # noqa
from tools.mix_bgm import mix  # noqa
EP = HERE / 'ch9'
so = '--slides-only' in sys.argv
tl, t = run(EP, slides_only=so, out_voice='dep-pro-ch9-voice.mp4')
if so: sys.exit()
mix(EP, voice_mp4='dep-pro-ch9-voice.mp4', out_mp4='dep-pro-ch9.mp4')
shutil.move(str(EP / 'dep-pro-ch9.mp4'), str(HERE / 'dep-pro-ch9.mp4'))
titles = {
    '9-1': '大規模データ向けのスケーラブルなDeltaモデル',
    '9-2': 'Liquid Clusteringでレイアウト判断を簡素化',
    '9-3': 'Liquidとpartitioning／ZORDERを比較',
    '9-4': '分析向けディメンショナルモデル',
}
slides = parse(str(EP / 'script.md')); seen = []; lines = []
for e in tl:
    sec = slides[e['slide']-1]['secno']
    if sec not in seen:
        seen.append(sec); s = int(e['start']); lines.append(f"{s//60}:{s%60:02d} {sec} {titles[sec]}")
(HERE / 'chapters_ch9.txt').write_text('\n'.join(lines) + '\n', encoding='utf-8')
print('\n'.join(lines)); print('DONE', HERE / 'dep-pro-ch9.mp4', f'~{t+4:.1f}s')
