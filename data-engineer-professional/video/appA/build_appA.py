#!/usr/bin/env python3
"""付録A.4〜A.12 通し版（ローカルのみ・公開しない）。出力: dep-pro-appA.mp4, chapters_appA.txt
  python3 build_appA.py [--slides-only]

第0〜10章の完成フォルダには手を付けない。公開・push しない。
スライドタイトルは「付録A　…」、節番号は @sec: A.4 〜 A.12。
kit は第10章コピー（第0〜10章と付録Aの章ラベル、タイトル除去の \\d+ / 付録A 済み）。
"""
from pathlib import Path
import sys, shutil
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'kit'))
from tools.render import run, parse  # noqa
from tools.mix_bgm import mix  # noqa
EP = HERE / 'appA'
so = '--slides-only' in sys.argv
tl, t = run(EP, slides_only=so, out_voice='dep-pro-appA-voice.mp4')
if so: sys.exit()
mix(EP, voice_mp4='dep-pro-appA-voice.mp4', out_mp4='dep-pro-appA.mp4')
shutil.move(str(EP / 'dep-pro-appA.mp4'), str(HERE / 'dep-pro-appA.mp4'))
titles = {
    'A.4': '新1. コード開発（23%）',
    'A.5': '新2. データ取り込みと取得（12%）',
    'A.6': '新3. データ操作（12%）',
    'A.7': '新4. モニタリングとアラート（10%）',
    'A.8': '新5. コスト・パフォーマンス最適化（15%）',
    'A.9': '新6. データセキュリティとコンプライアンス（8%）',
    'A.10': '新7. データガバナンス（5%）',
    'A.11': '新8. デバッグとデプロイ（10%）',
    'A.12': '新9. データモデリング（5%）',
}
slides = parse(str(EP / 'script.md')); seen = []; lines = []
for e in tl:
    sec = slides[e['slide']-1]['secno']
    if sec not in seen:
        seen.append(sec); s = int(e['start']); lines.append(f"{s//60}:{s%60:02d} {sec} {titles[sec]}")
(HERE / 'chapters_appA.txt').write_text('\n'.join(lines) + '\n', encoding='utf-8')
print('\n'.join(lines)); print('DONE', HERE / 'dep-pro-appA.mp4', f'~{t+4:.1f}s')
