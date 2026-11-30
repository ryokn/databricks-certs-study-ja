"""学習ガイドの Markdown から、外部依存のない単一 HTML を生成して検査する。標準ライブラリのみ。

本文は Markdown をそのまま変換する。更新箇所の分類（UPDATES）と図の短いラベルだけをここに持ち、
どちらも Markdown 内の文と食い違えば生成が失敗する。
対応する Markdown 記法は、このガイドで使っている範囲だけ。
"""
import html
import json
import re
from html.parser import HTMLParser
from pathlib import Path

BASE = Path(__file__).resolve().parent
ROOT = BASE.parent
SOURCE = ROOT / 'databricks-de-professional-study-guide.md'
OUTPUT = SOURCE.with_suffix('.html')

KINDS = {'new': '追記', 'chg': '変更', 'out': '対象外'}

# (種類, 章, 印を付ける見出し（アンカーまたは見出し文）, 一覧の名前, Markdown からの引用)
UPDATES = [
    ('new', 1, ['new-streaming'], '状態付きStreaming',
     '新しい目標は、watermark、出力モード、foreachBatch、checkpointを、障害後も状態を二重に数えない復旧とセットで説明できることです。'),
    ('new', 1, ['new-scd'], 'AUTO CDCのSCD Type 1 / 2',
     '上の1.7のAUTO CDCに、`stored_as_scd_type` が明示されました。'),
    ('new', 1, ['サーバーレスの性能モードと、SQL / UCの関数'], 'サーバーレスの性能モードと、SQL / UCの関数',
     'UDFはPandasとPythonに加え、SQLとUnity Catalog関数が範囲に入ります。'),
    ('chg', 1, ['sec-1-6'], 'STとMVの扱う章',
     '事前集計としてのマテリアライズドビューと、定義を再利用するMetric Viewsは第9章です。'),
    ('out', 1, ['sec-1-11'], '組み込みデバッガー',
     '組み込みデバッガーは目標から外れています。'),
    ('chg', 2, ['ch-2'], '共有とフェデレーションを統合',
     '旧い取り込みの区分に、独立していた共有とフェデレーションが入りました。'),
    ('new', 2, ['new-iceberg'], 'Icebergと、形式の列挙の変化',
     '切り替え前の列挙にあった ORC、AVRO、XML、テキストは、この列挙にはありません。'),
    ('new', 2, ['new-connect'], 'Lakeflowの増分CDCとLakeflow Connect',
     'Lakeflow Connectは、SQL Server、MySQL、PostgreSQL から挿入・更新・削除を、カスタムの抽出コードを最小にして取り込むマネージドコネクタです。'),
    ('out', 2, ['sec-7-2'], 'Deltaの追記専用パイプライン',
     'Deltaの追記専用パイプラインは、独立した目標から外れています。'),
    ('new', 2, ['new-sharing'], 'OpenSharing・Clean Rooms・Federation',
     'OpenSharingは、Delta Sharingを、今のガイドの呼び方でまとめたものです。'),
    ('out', 2, ['sec-10-3'], '任意のcomputeへのライブ共有',
     '「任意のコンピューティング基盤へのライブ共有」は独立目標から外れ、OpenSharing（D2DとDatabricks-to-Open）に吸収されています。'),
    ('chg', 3, ['ch-3'], '「データ操作」へ改称',
     '旧い「変換・クレンジング・品質」が、名前を「データ操作」に変えて12%になっています。'),
    ('new', 3, ['new-variant'], 'VARIANT',
     '半構造化データのVARIANTと、`ai_query` によるエンリッチメントが加わります。'),
    ('new', 3, ['new-ai'], 'ai_query',
     'AI Functionsの `ai_query` は、SQLの中からモデル推論を呼び、分類や文章の補完を列として足す関数です。'),
    ('out', 3, ['sec-3-2'], 'クラシックAuto Loaderでの隔離',
     'クラシックAuto Loaderで隔離先を自作する目標は外れています。'),
    ('new', 4, ['ch-4'], '取得経路にSDK',
     'ジョブとパイプラインの取得には REST API、CLIに加えSDKが入ります。'),
    ('out', 4, ['sec-4-2'], '監視手段のQuery Profile UI・Spark UI',
     'Query Profile UIとSpark UIを監視の手段として使う目標は外れています。'),
    ('chg', 4, ['sec-4-b'], 'アラートの対象が拡大',
     'アラートは SQL Alerts という狭い名前から、Databricks Lakehouseのアラートへ広がっています。'),
    ('chg', 5, ['sec-2-1'], 'マネージドテーブルの説明範囲',
     'Unity Catalogのマネージドテーブルに加え、Predictive Optimizationとリキッドクラスタリングが、運用とメンテナンスの負担をどう減らすかが同じ説明に入ります。'),
    ('chg', 5, ['CDFは変更の公開', 'sec-2-4'], 'CDFは「変更の公開」が前面に',
     '切り替え前の「Streaming Tableの制限とレイテンシを解消する」という書き方から、公開の目的が前面に出ています。'),
    ('new', 5, ['new-perf'], 'Predictive Optimization',
     'Predictive Optimizationは、UCのマネージドテーブルに対して、OPTIMIZEやVACUUMなどの保守をプラットフォームが選んで実行する機能です。'),
    ('new', 5, ['リキッドクラスタリングと CLUSTER BY AUTO'], 'CLUSTER BY AUTO',
     'CLUSTER BY AUTOは、クラスタリング列を自分で固定せず、クエリのパターンからプラットフォームに選ばせます。'),
    ('new', 5, ['Delta cache'], 'Delta cache',
     'Delta cacheは、同じデータファイルの繰り返し読み取りを速くするために、ワーカーのローカルディスクへデータを載せるキャッシュです。'),
    ('chg', 5, ['sec-9-2', 'sec-9-3'], 'Liquidとpartitioning／ZORDERの比較が第5章へ',
     'リキッドクラスタリングによるレイアウト判断と、パーティション／ZORDERとの比較は第5章の最適化です。'),
    ('new', 6, ['new-abac'], 'タグに基づくABAC',
     'タグを属性として強制へつなぐABACがこの章で加わります。'),
    ('out', 8, ['sec-6-3'], 'event log・Spark UIでのパイプラインデバッグ',
     'Pipeline event logとSpark UIでパイプラインをデバッグする独立目標は外れています。'),
    ('new', 9, ['new-metric'], 'Materialized ViewとMetric Views',
     'ディメンショナルモデルの目標に、二つの道具が明示されました。'),
]

SHORT = ['', 'コード開発', '取り込みと取得', 'データ操作', 'モニタリング', 'コストと性能',
         'セキュリティ', 'ガバナンス', 'デバッグとデプロイ', 'データモデリング']

# 見出しの末尾に足す役割の図。ラベルは Markdown 内の語句に限る。
ROLE_FIGURES = {
    'new-streaming': ('状態付きStreamingで分けて説明する4つ', [
        ('watermark', '遅延イベントの状態を捨てる境界', ''),
        ('出力モード', '状態から何を下流へ書くか', ''),
        ('foreachBatch', 'マイクロバッチごとに任意の書き込みを挟む口', ''),
        ('checkpoint', 'オフセットと状態の復旧場所', ''),
    ]),
    'new-scd': ('三つの「CDC」は役割が違う', [
        ('Lakeflow Connect／増分CDCパイプライン', 'ソースから変更イベントをレイクハウスへ運ぶ', '第2章'),
        ('AUTO CDC', '変更をターゲット表へ適用する', '第1章'),
        ('CDF', '変更を下流へ公開する', '第5章'),
    ]),
}

LABELS = '何か|なぜ|仕組み|頻出・罠|基礎'
ANCHOR = re.compile(r'<a id="([\w-]+)"></a>')
HEADING = re.compile(r'(#{1,4}) (.+)')
ITEM = re.compile(r'( *)(-|\d+\.) (.*)')
REF_DEF = re.compile(r'\[([A-Z]+)\]: (\S+)')


def cells(row):
    return [c.strip() for c in row.strip().strip('|').split('|')]


class Renderer:
    def __init__(self, refs):
        self.refs = refs
        self.checks = 0

    def inline(self, text):
        codes = []

        def keep(match):
            codes.append(f'<code>{html.escape(match[1])}</code>')
            return f'\x00{len(codes) - 1}\x00'

        text = html.escape(re.sub(r'`([^`]+)`', keep, text), quote=False)

        def link(label, url, cls=''):
            return f'<a{cls} href="{url.replace(chr(34), "%22")}">{label}</a>'

        text = re.sub(r'\[([^\]]+)\]\(([^)\s]+)\)', lambda m: link(m[1], m[2]), text)
        text = re.sub(r'\[([^\]]+)\]\[([A-Z]+)\]', lambda m: link(m[1], self.refs[m[2]]), text)
        text = re.sub(r'\[([A-Z]+)\]', lambda m: link(m[1], self.refs[m[1]], ' class="ref"'), text)
        text = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', text)
        return re.sub(r'\x00(\d+)\x00', lambda m: codes[int(m[1])], text)

    def table(self, rows):
        head = cells(rows[0])
        align = [' class="num"' if c.endswith(':') else '' for c in cells(rows[1])]
        out = ['<div class="table"><table><thead><tr>']
        out += [f'<th{a}>{self.inline(c)}</th>' for c, a in zip(head, align)]
        out.append('</tr></thead><tbody>')
        for row in rows[2:]:
            out.append('<tr>' + ''.join(
                f'<td{a} data-label="{html.escape(h.replace("`", ""))}"><div>{self.inline(c)}</div></td>'
                for c, a, h in zip(cells(row), align, head)) + '</tr>')
        return ''.join(out) + '</tbody></table></div>'

    def list_(self, lines):
        """入れ子の箇条書き。チェックリストは操作できるチェックボックスにする。"""
        out, stack = [], []
        for line in lines:
            indent, mark, text = ITEM.fullmatch(line).groups()
            depth, tag = len(indent), 'ul' if mark == '-' else 'ol'
            while stack and depth < stack[-1][0]:
                out.append(f'</li></{stack.pop()[1]}>')
            if stack and depth == stack[-1][0]:
                out.append('</li>')
            else:
                stack.append((depth, tag))
                out.append(f'<{tag}>')
            if text.startswith('[ ] '):
                self.checks += 1
                out.append(f'<li class="check"><label><input type="checkbox" data-check="{self.checks}">'
                           f'<span>{self.inline(text[4:])}</span></label>')
            else:
                out.append(f'<li>{self.inline(text)}')
        while stack:
            out.append(f'</li></{stack.pop()[1]}>')
        return ''.join(out)

    def code(self, lang, lines):
        if lang == 'text' and any('→' in line for line in lines):
            return flow(lines)
        return f'<pre data-lang="{lang}"><code>{html.escape(chr(10).join(lines))}</code></pre>'

    def blocks(self, lines):
        out, i = [], 0
        while i < len(lines):
            line = lines[i]
            if not line.strip():
                i += 1
            elif match := ANCHOR.fullmatch(line):
                out.append(f'<span id="{match[1]}"></span>')
                i += 1
            elif line.startswith('```'):
                end = lines.index('```', i + 1)
                out.append(self.code(line[3:], lines[i + 1:end]))
                i = end + 1
            elif line.startswith('|') or line.startswith('>'):
                j = i
                while j < len(lines) and lines[j].startswith(line[0]):
                    j += 1
                if line[0] == '|':
                    out.append(self.table(lines[i:j]))
                else:
                    inner = [re.sub(r'^> ?', '', x) for x in lines[i:j]]
                    out.append(f'<blockquote>{self.blocks(inner)}</blockquote>')
                i = j
            elif match := re.match(rf'\*\*({LABELS})\*\*：(.*)', line):
                # 「何か／なぜ／仕組み／頻出・罠」は、見出し語と本文を横並びにする。
                label, rest = match[1], match[2]
                j = i + 1
                while j < len(lines) and lines[j].strip() and not lines[j].startswith(('```', '|', '**')):
                    j += 1
                parts = re.split(rf' ?(?=\*\*(?:{LABELS})\*\*：)', rest)
                body = ([parts[0]] if parts[0] else []) + lines[i + 1:j]
                cls = ' trap' if label == '頻出・罠' else ''
                out.append(f'<div class="field{cls}"><b>{label}</b><div>{self.blocks(body)}</div></div>')
                if len(parts) > 1:
                    out.append(self.blocks(parts[1:]))
                i = j
            elif ITEM.fullmatch(line):
                j = i
                while j < len(lines) and ITEM.fullmatch(lines[j]):
                    j += 1
                out.append(self.list_(lines[i:j]))
                i = j
            else:
                j = i + 1
                while j < len(lines) and lines[j].strip() and not (
                        lines[j].startswith(('```', '|', '>', '<a ', '**')) or ITEM.fullmatch(lines[j])):
                    j += 1
                out.append(f'<p>{"".join(self.inline(x) for x in lines[i:j])}</p>')
                i = j
        return ''.join(out)


def flow(lines):
    """「→」を含む text ブロックを流れの図にする。"""
    rows = []
    for line in (x.strip() for x in lines if x.strip()):
        if line.startswith('→') and rows:
            rows[-1] += ' ' + line
        else:
            rows.append(line)
    out = ['<figure class="flow">']
    for row in rows:
        if '→' not in row:
            out.append(f'<p>{html.escape(row)}</p>')
            continue
        title = ''
        if match := re.match(r'([^→：:]+)[：:] ?(.*)', row):
            title, row = f'<p>{html.escape(match[1])}</p>', match[2]
        steps = ''.join(
            f'<li class="{"bad" if "失敗" in s else "idle" if "未実行" in s else ""}">{html.escape(s.strip())}</li>'
            for s in row.split('→'))
        out.append(f'{title}<ol>{steps}</ol>')
    return ''.join(out) + '</figure>'


def role_figure(key):
    title, roles = ROLE_FIGURES[key]
    items = ''.join(
        f'<li><b>{html.escape(name)}</b><span>{html.escape(role)}</span>'
        f'{f"<small>{where}</small>" if where else ""}</li>'
        for name, role, where in roles)
    return f'<figure class="roles"><figcaption>{title}</figcaption><ul>{items}</ul></figure>'


def parse(markdown):
    """見出しごとの節に分ける。見出し直前のアンカーは、その節に含める。"""
    sections, pending, fenced = [], [], False
    current = None
    for line in markdown.splitlines():
        if REF_DEF.fullmatch(line):
            continue
        if line.startswith('```'):
            fenced = not fenced
        heading = None if fenced else HEADING.fullmatch(line)
        if heading:
            current = {'level': len(heading[1]), 'title': heading[2], 'anchors': pending, 'lines': []}
            sections.append(current)
            pending = []
        elif not fenced and ANCHOR.fullmatch(line):
            pending.append(ANCHOR.fullmatch(line)[1])
        elif current:
            if pending and line.strip():
                current['lines'] += pending_lines(pending)
                pending = []
            current['lines'].append(line)
    return sections


def pending_lines(anchors):
    return [f'<a id="{a}"></a>' for a in anchors]


def chapter_rows(sections):
    """章立て一覧の表を (章番号, 名前, 要約, 時間, 配点) にする。"""
    listing = next(s for s in sections if s['title'] == '章立て一覧')
    rows = [cells(x) for x in listing['lines'] if re.match(r'\| \d', x)]
    chapters = []
    for number, link, summary, hours in rows:
        title = re.match(r'\[(.+)\]\(#ch-\d+\)', link)[1]
        weight = re.search(r'（(\d+)%）$', title)
        chapters.append({'n': int(number), 'title': re.sub(r'（\d+%）$', '', title), 'full': title,
                         'summary': summary, 'hours': hours, 'weight': int(weight[1]) if weight else None})
    notes = [x for x in listing['lines'] if x.strip() and not x.startswith(('|', '<a '))]
    return chapters, notes


def hours_value(text):
    match = re.fullmatch(r'約([\d.]+)(時間|分)', text)
    return float(match[1]) / (60 if match[2] == '分' else 1)


def badge(kind, text=''):
    return f'<span class="badge {kind}">{KINDS[kind]}{f"：{html.escape(text)}" if text else ""}</span>'


def counts(updates):
    return ''.join(
        f'<span class="badge {kind}">{label} {n}</span>'
        for kind, label in KINDS.items() if (n := sum(u['kind'] == kind for u in updates)))


def mapping_svg(sections):
    """0.4 の表から、旧10区分 → 今の9区分の対応図を作る。"""
    table = next(s for s in sections if s['title'].startswith('0.4 '))
    old = []
    for line in table['lines']:
        if not re.match(r'\| \d', line):
            continue
        source, move, target = cells(line)
        number, name = source.split(' ', 1)
        weight = re.search(r'（(\d+%)）', name)
        old.append((int(number), re.sub(r'（.*）', '', name), weight[1] if weight else '', move,
                    [int(x) for x in re.findall(r'第(\d+)章', target)]))
    assert [o[0] for o in old] == list(range(1, 11)), old
    outline = next(s for s in sections if s['title'].startswith('0.3 '))
    weights = {int(c[0]): c[2] for c in (cells(x) for x in outline['lines'] if re.match(r'\| \d', x))}

    def old_y(n):
        return 28 + (n - 1) * 52

    def new_y(n):
        return 28 + (n - 1) * 52 + 26

    out = ['<svg viewBox="0 0 420 552" role="img" aria-labelledby="map-title">'
           '<title id="map-title">旧10区分から今の9区分への対応図。詳しくは0.4の表。</title>'
           '<text class="head" x="2" y="15">旧10区分</text><text class="head" x="418" y="15" text-anchor="end">今の9区分</text>']
    kinds = {'引き継ぎ': 'keep', '土台': 'base', '改称': 'chg', '統合': 'move', '分割': 'move'}
    for n, _, _, move, targets in old:
        for target in targets:
            y1, y2 = old_y(n) + 20, new_y(target) + 20
            out.append(f'<path class="{kinds[move]}" d="M181 {y1} C219 {y1} 214 {y2} 252 {y2}"/>')
    for n, name, weight, move, _ in old:
        y = old_y(n)
        sub = '・'.join(x for x in (weight, move) if x)
        out.append(f'<g class="old {kinds[move]}"><rect x="1" y="{y}" width="180" height="40" rx="4"/>'
                   f'<text x="8" y="{y + 17}">{n} {html.escape(name)}</text>'
                   f'<text class="sub" x="8" y="{y + 33}">{sub}</text></g>')
    for n in range(1, 10):
        y = new_y(n)
        out.append(f'<a href="#ch-{n}"><g class="new-box"><rect x="252" y="{y}" width="167" height="40" rx="4"/>'
                   f'<text x="260" y="{y + 17}">{n} {SHORT[n]}</text>'
                   f'<text class="sub" x="260" y="{y + 33}">{weights[n]}</text></g></a>')
    return ''.join(out) + '</svg>'


def build(markdown):
    refs = dict(REF_DEF.findall(markdown))
    render = Renderer(refs)
    sections = parse(markdown)
    chapters, notes = chapter_rows(sections)
    updates = [dict(zip(('kind', 'ch', 'keys', 'name', 'quote'), u)) for u in UPDATES]

    # 節ごとの id と、その節に付く更新箇所を決める。
    used = set()
    for index, section in enumerate(sections):
        anchors = section['anchors']
        keys = set(anchors) | {section['title']}
        section['updates'] = [u for u in updates if keys & set(u['keys'])]
        for u in section['updates']:
            used |= keys & set(u['keys'])
            u.setdefault('target', anchors[-1] if anchors else f'h-{index}')
        section['id'] = anchors[-1] if anchors else f'h-{index}'
        section['keys'] = keys
    missing = {k for u in updates for k in u['keys']} - used
    assert not missing, f'更新箇所の見出しが Markdown に無い: {missing}'

    def heading(section, chapter):
        title = section['title']
        number = re.match(r'(\d+\.(?:\d+|[A-Z])(?:\.\d+)?) (.*)', title)
        if number and chapter:
            old = '<small title="模試対応表の旧番号">旧</small>' if chapter['n'] else ''
            title_html = f'<span class="no">{old}{number[1]}</span> {render.inline(number[2])}'
        else:
            title_html = render.inline(title)
        marks = ''.join(badge(u['kind'], '' if u['name'] == title else u['name']) for u in section['updates'])
        anchors = ''.join(f'<span id="{a}"></span>' for a in section['anchors'][:-1])
        level = section['level']
        return f'{anchors}<h{level}>{title_html}</h{level}>{f"<p class=marks>{marks}</p>" if marks else ""}'

    body, nav_subs, chapter, open_chapter = [], {}, None, False
    intro, review = '', []
    in_review = False
    for section in sections:
        title, level = section['title'], section['level']
        if level == 1:
            intro = [x for x in section['lines'] if x.strip()]
            page_title = title
            continue
        if title in ('目次', '章立て一覧'):
            continue  # 固定目次と章の一覧カードに置き換える
        number = re.match(r'(\d+)\. ', title) if level == 2 else None
        if level == 2:
            in_review = title == '直近1週間の総復習'
        if number:
            if open_chapter:
                body.append('</article>')
            chapter = chapters[int(number[1])]
            assert chapter['full'] == title[len(number[0]):], title
            nav_subs[chapter['n']] = []
            mine = [u for u in updates if u['ch'] == chapter['n']]
            meta = []
            if chapter['weight']:
                meta.append(f'<span>配点 <b>{chapter["weight"]}%</b></span>')
            meta.append(f'<span>学習時間の目安 <b>{chapter["hours"]}</b></span>')
            anchors = ''.join(f'<span id="{a}"></span>' for a in section['anchors'] if a != f'ch-{chapter["n"]}')
            panel = ''
            if mine:
                items = ''.join(f'<li>{badge(u["kind"])}<a href="#{u["target"]}">'
                                f'{html.escape(u["name"])}</a></li>' for u in mine)
                panel = f'<div class="changes"><b>この章の更新箇所</b><ul>{items}</ul></div>'
            body.append(
                f'<article class="chapter" id="ch-{chapter["n"]}" data-ch="{chapter["n"]}">{anchors}'
                f'<header><h2><span class="chno">第{chapter["n"]}章</span> '
                f'<span class="sr">{chapter["n"]}. </span>{html.escape(chapter["full"])}</h2>'
                f'<p class="meta">{"".join(meta)}</p>{panel}</header>')
            open_chapter = True
            body.append(render.blocks(section['lines']))
            continue
        content = heading(section, chapter) + render.blocks(section['lines'])
        for key in section['keys'] & set(ROLE_FIGURES):
            content += role_figure(key)
        classes = ' '.join(['sec', f'l{level}'] + sorted({'u-' + u['kind'] for u in section['updates']}))
        wrapped = f'<section class="{classes}" id="{section["id"]}">{content}</section>'
        if chapter is None:
            assert in_review, title
            review.append(wrapped)
        else:
            body.append(wrapped)
            nav_subs[chapter['n']].append((section['id'], title, section['updates']))
    body.append('</article>')
    page = ''.join(body)

    total = sum(hours_value(c['hours']) for c in chapters)

    nav = []
    for c in chapters:
        n = c['n']
        mine = [u for u in updates if u['ch'] == n]
        dots = ''.join(f'<i class="{u["kind"]}"></i>' for u in sorted(mine, key=lambda u: list(KINDS).index(u['kind'])))
        subs = ''.join(
            f'<li><a href="#{sid}">{html.escape(t.replace("`", "").replace("★", ""))}'
            f'{"".join(f"<i class={k}></i>" for k in sorted({u["kind"] for u in ups}))}</a></li>'
            for sid, t, ups in nav_subs[n])
        name = SHORT[n] if 0 < n < 10 else re.sub(r'（.*）', '', c['title'])
        weight = f'{c["weight"]}%・' if c['weight'] else ''
        label = f'<span class="dots" role="img" aria-label="更新箇所{len(mine)}件">{dots}</span>' if mine else ''
        nav.append(f'<li data-ch="{n}"><a href="#ch-{n}"><b>{n}</b><span>{html.escape(name)}'
                   f'<small>{weight}{c["hours"]}</small></span>{label}</a>'
                   f'{f"<ul>{subs}</ul>" if subs else ""}</li>')

    strip = ''.join(
        f'<a href="#ch-{c["n"]}" style="flex-grow:{c["weight"]}" title="第{c["n"]}章 {html.escape(c["title"])} {c["weight"]}%">'
        f'<b>{c["n"]}</b><small>{c["weight"]}%</small></a>'
        for c in chapters if c['weight'])

    rows = []
    for c in chapters:
        mine = sorted((u for u in updates if u['ch'] == c['n']), key=lambda u: list(KINDS).index(u['kind']))
        if not mine:
            continue
        items = ''.join(
            f'<li>{badge(u["kind"])}<div><a href="#{u["target"]}">{html.escape(u["name"])}</a>'
            f'<p>{render.inline(u["quote"])}</p></div></li>' for u in mine)
        rows.append(f'<details open><summary><b>第{c["n"]}章 {SHORT[c["n"]]}</b>{counts(mine)}</summary><ul>{items}</ul></details>')

    cards = []
    for c in chapters:
        mine = [u for u in updates if u['ch'] == c['n']]
        weight = (f'<span class="bar"><i style="width:{c["weight"] / max(x["weight"] or 0 for x in chapters):.0%}"></i></span>'
                  if c['weight'] else '')
        cards.append(
            f'<li><a href="#ch-{c["n"]}"><span class="chno">第{c["n"]}章</span><span class="hours">{c["hours"]}</span>'
            f'<h3>{html.escape(c["full"])}</h3>{weight}<p>{render.inline(c["summary"])}</p>'
            f'<span class="tags">{counts(mine) or "<span class=none>更新の印なし</span>"}</span></a></li>')

    total_text = f'{total:g}'
    legend = (f'<ul class="legend"><li>{badge("new")}新しく書き足された内容</li>'
              f'<li>{badge("chg")}改称・統合・移動・位置づけの変更</li>'
              f'<li>{badge("out")}独立した目標から外れた、または吸収された内容</li></ul>')

    template = (BASE / 'guide_template.html').read_text()
    values = {
        'TITLE': html.escape(page_title),
        'LEAD': render.inline(intro[0]),
        'ABOUT': render.blocks([x for line in intro[1:] for x in (line, '')]),
        'STRIP': strip,
        'NAV': ''.join(nav),
        'TOTAL': total_text,
        'COUNT': str(len(updates)),
        'COUNTS': counts(updates),
        'LEGEND': legend,
        'UPDATES': ''.join(rows),
        'NOTES': render.blocks([x for line in notes for x in (line, '')]),
        'CARDS': ''.join(cards),
        'MAP': mapping_svg(sections),
        'REVIEW': ''.join(review),
        'BODY': page,
    }
    output = re.sub(r'__([A-Z]+)__', lambda m: values[m[1]], template)
    return output, updates


class Collector(HTMLParser):
    def __init__(self):
        super().__init__()
        self.text, self.ids, self.hrefs, self.external, self.skip = [], [], [], [], 0

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag in ('style', 'script'):
            self.skip += 1
        if 'id' in attrs:
            self.ids.append(attrs['id'])
        if tag == 'a' and attrs.get('href', '').startswith('#'):
            self.hrefs.append(attrs['href'][1:])
        if tag in ('link', 'iframe', 'object', 'embed') or 'src' in attrs:
            self.external.append((tag, attrs))

    def handle_endtag(self, tag):
        if tag in ('style', 'script'):
            self.skip -= 1

    def handle_data(self, data):
        if not self.skip:
            self.text.append(data)


def squash(text):
    return re.sub(r'\s+', '', text)


def plain(text):
    text = re.sub(r'\[([^\]]+)\](?:\([^)\s]+\)|\[[A-Z]+\])', r'\1', text)
    text = re.sub(r'\[([A-Z]+)\]', r'\1', text)
    return text.replace('**', '').replace('`', '')


def source_fragments(markdown):
    """HTML に必ず現れるべき本文の断片。固定目次（## 目次）だけは対象外。"""
    fenced = skipping = False
    for line in markdown.splitlines():
        if line.startswith('```'):
            fenced = not fenced
            continue
        if fenced:
            yield from (part for part in line.split('→'))
            continue
        if line == '## 目次':
            skipping = True
        elif line.startswith('## '):
            skipping = False
        if skipping or ANCHOR.fullmatch(line) or REF_DEF.fullmatch(line) or re.fullmatch(r'[|:\- ]+', line):
            continue
        if line.startswith('| 章番号 |'):  # 章の一覧はカードにするので、表の見出し行は出ない
            continue
        if line.startswith('|'):
            yield from (plain(c) for c in cells(line))
            continue
        line = re.sub(r'^(#+ |> ?| *- \[ \] | *- |\d+\. )', '', line)
        yield from (plain(p) for p in re.split(rf'\*\*(?:{LABELS})\*\*：', line))


def check(markdown, output, updates):
    page = Collector()
    page.feed(output)
    text = squash(''.join(page.text))

    # 本文が欠けていない。flow() は「：」の前を図の題にするので、区切りの「：」は比較から除く。
    loose = re.sub('[：:]', '', text)
    lost = [f for f in source_fragments(markdown) if re.sub('[：:]', '', squash(f)) not in loose]
    assert not lost, f'HTML に無い本文: {lost[:5]}'

    # 引用と図のラベルは Markdown に実在する。
    source = squash(plain(markdown))
    for u in updates:
        assert squash(plain(u['quote'])) in source, f'引用が Markdown に無い: {u["quote"]}'
    for _, roles in ROLE_FIGURES.values():
        for name, role, _ in roles:
            for label in [*name.split('／'), role]:
                assert squash(label) in source, f'図のラベルが Markdown に無い: {label}'

    duplicated = {i for i in page.ids if page.ids.count(i) > 1}
    assert not duplicated, f'id の重複: {duplicated}'
    broken = set(page.hrefs) - set(page.ids)
    assert not broken, f'リンク先が無い: {broken}'
    lost_anchors = set(ANCHOR.findall(markdown)) - set(page.ids) - {'toc'}
    assert not lost_anchors, f'アンカーが無い: {lost_anchors}'
    assert not page.external, page.external
    assert not re.search(r'@import|url\(\s*["\']?(?:https?:)?//|__[A-Z]+__', output)

    # 模擬試験の問題は載せない。
    for path in (BASE / 'questions.json', BASE / 'hard-new-domains' / 'questions.json'):
        data = json.loads(path.read_text())
        questions = data if isinstance(data, list) else data['questions']
        for question in questions:
            assert squash(question['prompt']) not in text, f'問題文が混入: {question["id"]}'


if __name__ == '__main__':
    markdown = SOURCE.read_text()
    output, updates = build(markdown)
    check(markdown, output, updates)
    OUTPUT.write_text(output)
    by_kind = '、'.join(f'{label}{sum(u["kind"] == k for u in updates)}' for k, label in KINDS.items())
    print(f'OK {OUTPUT.name}: 更新箇所 {len(updates)}件（{by_kind}）、{len(output.encode()) // 1024} KiB')
