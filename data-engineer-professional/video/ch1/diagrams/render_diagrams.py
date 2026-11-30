#!/usr/bin/env python3
"""diagrams/src/*.mmd → png/*.png（動画用）と *.svg（参照用）を作る。
mermaid-cli 12.x（npx）＋ローカル google-chrome。シーケンス図(fig4)は
mermaid 12 で messageFontSize が効かないため、themeCSS で文字を大きくし、
SVG のメッセージ文字を 7px 上へずらしてから Chrome でPNG化する。
"""
import subprocess, re, os, pathlib
D = pathlib.Path(__file__).resolve().parent
env = dict(os.environ, PUPPETEER_SKIP_DOWNLOAD='1')
def mmdc(src, out, *extra):
    subprocess.run(['npx', '-y', '@mermaid-js/mermaid-cli', '-i', str(src), '-o', str(out),
                    '-p', str(D/'puppeteer.json'), '-c', str(D/'mermaid-config.json'), '-b', 'white', *extra],
                   check=True, env=env, capture_output=True)
for src in sorted((D/'src').glob('*.mmd')):
    png = D/'png'/(src.stem+'.png'); svg = D/(src.stem+'.svg')
    mmdc(src, svg)
    if 'sequenceDiagram' not in src.read_text():
        mmdc(src, png, '-s', '2'); continue
    s = svg.read_text()
    s = re.sub(r'(<text[^>]*? y=")([\d.]+)("[^>]*class="messageText")', lambda m: m.group(1)+str(float(m.group(2))-7)+m.group(3), s)
    svg.write_text(s)
    vb = [float(x) for x in re.search(r'viewBox="([\d.\- ]+)"', s).group(1).split()]
    w, h = int(vb[2]), int(vb[3])
    s = re.sub(r'style="max-width:[^"]*"', '', s, count=1).replace('<svg', f'<svg width="{w}" height="{h}"', 1)
    html = pathlib.Path('/tmp')/(src.stem+'.html')
    html.write_text('<html><body style="margin:0;background:white">'+s+'</body></html>')
    subprocess.run(['google-chrome', '--headless=new', '--no-sandbox', '--disable-gpu', '--hide-scrollbars',
                    '--force-device-scale-factor=4', f'--window-size={w},{h}', f'--screenshot={png}', f'file://{html}'],
                   check=True, capture_output=True)
    print('seq', png)
print('done')
