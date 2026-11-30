#!/usr/bin/env python3
"""第0章 通し版: ch0-all/script.md（0-1〜0-8を連結）を1本にレンダリング。
BGMは全体で1回だけループ（冒頭フェードイン・末尾フェードアウト）、エンドカードは最後に1枚。
出力: dep-pro-ch0.mp4, chapters_ch0.txt（ローカルのみ・公開しない）
"""
from pathlib import Path
import sys, json, shutil
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'kit'))
from tools.render import run, parse  # noqa
from tools.mix_bgm import mix  # noqa
EP = HERE / 'ch0-all'
tl, t = run(EP, out_voice='dep-pro-ch0-voice.mp4')
mix(EP, voice_mp4='dep-pro-ch0-voice.mp4', out_mp4='dep-pro-ch0.mp4')
shutil.move(str(EP / 'dep-pro-ch0.mp4'), str(HERE / 'dep-pro-ch0.mp4'))
titles = {'0-1':'一次情報の版と食い違い','0-2':'試験情報','0-3':'現行試験の配点と本書の章順・新9区分','0-4':'現行Exam Outlineの全項目対応表',
          '0-5':'1週間集中プラン','0-6':'新旧名称','0-7':'初学者向け3〜4週間プラン','0-8':'初学者のための用語と例の前提'}
slides = parse(str(EP / 'script.md')); seen = []; lines = []
for e in tl:
    sec = slides[e['slide']-1]['secno']
    if sec not in seen:
        seen.append(sec); s = int(e['start']); lines.append(f"{s//60}:{s%60:02d} {sec} {titles[sec]}")
(HERE / 'chapters_ch0.txt').write_text('\n'.join(lines) + '\n', encoding='utf-8')
print('\n'.join(lines)); print('DONE', HERE / 'dep-pro-ch0.mp4', f'~{t+4:.1f}s')
