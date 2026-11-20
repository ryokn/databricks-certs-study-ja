#!/usr/bin/env python3
"""第10章 通し版（ローカルのみ・公開しない）。出力: dep-pro-ch10.mp4, chapters_ch10.txt
  python3 build_ch10.py [--slides-only]

後の章（付録A.4〜A.12）は、このディレクトリをコピーして
  - build_chN.py / chN/script.md / 出力ファイル名 / titles を差し替える
  - kit はそのまま使う（第0〜10章と付録Aの章ラベル、第10章のタイトル除去正規表現済み）
  - スライドタイトルは「第N章　…」または「付録A　…」、節番号は @sec:
第0〜9章の完成フォルダには手を付けない。
"""
from pathlib import Path
import sys, shutil
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'kit'))
from tools.render import run, parse  # noqa
from tools.mix_bgm import mix  # noqa
EP = HERE / 'ch10'
so = '--slides-only' in sys.argv
tl, t = run(EP, slides_only=so, out_voice='dep-pro-ch10-voice.mp4')
if so: sys.exit()
mix(EP, voice_mp4='dep-pro-ch10-voice.mp4', out_mp4='dep-pro-ch10.mp4')
shutil.move(str(EP / 'dep-pro-ch10.mp4'), str(HERE / 'dep-pro-ch10.mp4'))
titles = {
    '10-1': 'Delta SharingのD2Dとオープン共有D2O',
    '10-2': '適切なガバナンスを持つLakehouse Federation',
    '10-3': '任意のコンピューティング基盤へのライブデータ共有',
}
slides = parse(str(EP / 'script.md')); seen = []; lines = []
for e in tl:
    sec = slides[e['slide']-1]['secno']
    if sec not in seen:
        seen.append(sec); s = int(e['start']); lines.append(f"{s//60}:{s%60:02d} {sec} {titles[sec]}")
(HERE / 'chapters_ch10.txt').write_text('\n'.join(lines) + '\n', encoding='utf-8')
print('\n'.join(lines)); print('DONE', HERE / 'dep-pro-ch10.mp4', f'~{t+4:.1f}s')
