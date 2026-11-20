#!/usr/bin/env python3
"""第5章 通し版（ローカルのみ・公開しない）。出力: dep-pro-ch5.mp4, chapters_ch5.txt
  python3 build_ch5.py [--slides-only]

後の章（6〜10、付録A.4〜A.12）は、このディレクトリをコピーして
  - build_chN.py / chN/script.md / 出力ファイル名 / titles を差し替える
  - kit はそのまま使う（第0〜10章と付録Aの章ラベル、第10章の章番号正規表現済み）
  - スライドタイトルは「第N章　…」または「付録A　…」、節番号は @sec:
第0〜4章の完成フォルダには手を付けない。
"""
from pathlib import Path
import sys, shutil
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'kit'))
from tools.render import run, parse  # noqa
from tools.mix_bgm import mix  # noqa
EP = HERE / 'ch5'
so = '--slides-only' in sys.argv
tl, t = run(EP, slides_only=so, out_voice='dep-pro-ch5-voice.mp4')
if so: sys.exit()
mix(EP, voice_mp4='dep-pro-ch5-voice.mp4', out_mp4='dep-pro-ch5.mp4')
shutil.move(str(EP / 'dep-pro-ch5.mp4'), str(HERE / 'dep-pro-ch5.mp4'))
titles = {
    '5-1': 'Workspace ACLと最小権限',
    '5-2': '行フィルターと列マスク',
    '5-3': 'ハッシュ化・トークン化・抑制・一般化',
    '5-4': 'PIIを検出・マスクするバッチ／Streamingパイプライン',
    '5-5': '保持ポリシーに準拠したパージ',
}
slides = parse(str(EP / 'script.md')); seen = []; lines = []
for e in tl:
    sec = slides[e['slide']-1]['secno']
    if sec not in seen:
        seen.append(sec); s = int(e['start']); lines.append(f"{s//60}:{s%60:02d} {sec} {titles[sec]}")
(HERE / 'chapters_ch5.txt').write_text('\n'.join(lines) + '\n', encoding='utf-8')
print('\n'.join(lines)); print('DONE', HERE / 'dep-pro-ch5.mp4', f'~{t+4:.1f}s')
