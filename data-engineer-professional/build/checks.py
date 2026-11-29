"""Consistency checks for the study pack. Standard library only. No network."""
import json
import re
from pathlib import Path

DOCS_PREFIX = 'https://docs.databricks.com/'


def load_json(path):
    return json.loads(Path(path).read_text())


def section_anchor(section):
    return 'sec-' + str(section).lower().replace('.', '-')


def guide_sections(guide_field):
    return [part.strip() for part in re.split(r'[・、]', guide_field) if part.strip()]


def markdown_question_map(guide_text):
    """Parse the outline table: coverage id -> question numbers."""
    found = {}
    for line in guide_text.splitlines():
        if not line.startswith('| D'):
            continue
        cells = [cell.strip() for cell in line.strip().strip('|').split('|')]
        if len(cells) < 4 or not re.fullmatch(r'D\d+\.[A-Za-z0-9.-]+', cells[0]):
            continue
        found[cells[0]] = [int(n) for n in re.findall(r'\d+', cells[-1])]
    return found


NEW_EXAM_WEIGHTS = [23, 12, 12, 10, 15, 8, 5, 10, 5]
NEW_EXAM_RELATIONS = {'引き継ぎ', '引き継ぎ・統合', '改称', '分割'}


def current_domains(raw):
    """Mock-exam domains. newExam is study metadata and is not a scored domain."""
    assert isinstance(raw, dict) and raw, 'domains.json is empty'
    assert 'newExam' in raw, 'domains.json is missing newExam metadata'
    current = {key: value for key, value in raw.items() if key != 'newExam'}
    assert current, 'current domains are missing'
    return current, raw['newExam']


def validate_new_exam(new_exam):
    domains = new_exam.get('domains')
    assert isinstance(domains, list) and len(domains) == 9, 'new exam must have 9 domains'
    weights = [item['weight'] for item in domains]
    assert weights == NEW_EXAM_WEIGHTS, weights
    assert sum(weights) == 100, 'new exam weights must total 100'
    assert [item['section'] for item in domains] == list(range(1, 10))
    for item in domains:
        assert item.get('name'), item
        assert item.get('relation') in NEW_EXAM_RELATIONS, item
        assert isinstance(item.get('fromSections'), list) and item['fromSections'], item
    removed = new_exam.get('removedObjectives')
    merged = new_exam.get('mergedDomains')
    split = new_exam.get('splitDomains')
    assert isinstance(removed, list) and removed, 'removed objectives must be listed'
    assert any(item.get('fromSection') == 4 and item.get('intoSection') == 2 for item in merged), merged
    assert any(item.get('fromSection') == 10 and 5 in item.get('intoSections', []) and 9 in item.get('intoSections', []) for item in split), split
    assert new_exam.get('scoredQuestions') == 60


def source_check_results(record):
    results = record.get('results') if isinstance(record, dict) else None
    if not isinstance(results, list):
        raise AssertionError('source-checks.json has no results list')
    return results


def validate(base=None):
    """Validate questions, domains, coverage, guide anchors, and recorded link checks.

    questions.json is the authored source. This function never rewrites it.
    """
    base = Path(base) if base else Path(__file__).resolve().parent
    root = base.parent
    questions = load_json(base / 'questions.json')
    domains, new_exam = current_domains(load_json(base / 'domains.json'))
    validate_new_exam(new_exam)
    coverage = load_json(base / 'coverage.json')
    guide = (root / 'databricks-de-professional-study-guide.md').read_text()
    checks = source_check_results(load_json(base / 'source-checks.json'))

    assert isinstance(questions, list) and questions, 'questions.json is empty'
    ja_guide_2026_11 = (
        'https://www.databricks.com/jp/sites/default/files/2026-11/'
        'Databricks-Certified-Data-Engineer-Professional-Exam-Guide-Oct-2026_JA.pdf'
    )
    assert ja_guide_2026_11 in guide, '2026-11 JA exam guide URL is missing'
    # JA 2026-11-20 and EN 2026-10-09: nine domains, weights already total 100%.
    official_outline = (
        ('Python および SQL を使用したデータ処理コードの開発', '23%'),
        ('データ取り込みと取得', '12%'),
        ('データ操作', '12%'),
        ('モニタリングとアラート', '10%'),
        ('コスト・パフォーマンス最適化', '15%'),
        ('データセキュリティとコンプライアンスの確保', '8%'),
        ('データガバナンス', '5%'),
        ('デバッグとデプロイ', '10%'),
        ('データモデリング', '5%'),
    )
    for name, weight in official_outline:
        assert name in guide, name
        assert weight in guide, weight
    assert '100%' in guide, 'official weights must be shown as totaling 100%'
    assert sum(int(weight.rstrip('%')) for _, weight in official_outline) == 100
    for topic in ('状態付き', 'stored_as_scd_type', 'Lakeflow Connect', 'Iceberg', 'VARIANT', 'ai_query', 'OpenSharing', 'Clean Rooms', 'Predictive Optimization', 'CLUSTER BY AUTO', 'Delta cache', 'ABAC', 'Metric Views'):
        assert topic in guide, topic
    assert isinstance(coverage, list) and coverage, 'coverage.json is empty'
    assert sum(d['weight'] for d in domains.values()) == 100, 'domain weights must total 100'
    assert sum(d['count'] for d in domains.values()) == len(questions), 'domain counts must equal question count'
    assert len({q['id'] for q in questions}) == len(questions), 'question ids must be unique'

    by_domain = {key: 0 for key in domains}
    for index, question in enumerate(questions, 1):
        expected_id = f'DEP-{index:02d}'
        assert question['id'] == expected_id, (question['id'], expected_id)
        assert question['domain'] in domains, question['id']
        by_domain[question['domain']] += 1
        assert question.get('original') is True, question['id']
        assert len(question['options']) == len(question['optionExplanations']) == 4, question['id']
        assert len(set(question['options'])) == 4, question['id']
        assert isinstance(question['answer'], int) and 0 <= question['answer'] < 4, question['id']
        assert question['source'].startswith(DOCS_PREFIX), question['id']
        assert question.get('prompt') and question.get('explanation'), question['id']
        assert isinstance(question.get('objectives'), list) and question['objectives'], question['id']
        for section in guide_sections(question['guide']):
            anchor = section_anchor(section)
            assert f'id="{anchor}"' in guide, f'{question["id"]} guide {section} missing #{anchor}'

    for key, domain in domains.items():
        assert by_domain[key] == domain['count'], (key, by_domain[key], domain['count'])
        assert domain['weight'] > 0 and domain['count'] > 0, key

    coverage_ids = []
    listed = {}
    kinds = {'objective': 0, 'group': 0, 'fragment': 0}
    for row in coverage:
        assert row.get('id') and row['id'] not in listed, row.get('id')
        assert row.get('kind') in kinds, row['id']
        kinds[row['kind']] += 1
        questions_for_row = row.get('questions')
        assert isinstance(questions_for_row, list) and len(questions_for_row) >= 1, row['id']
        anchor = section_anchor(row['section'])
        assert f'id="{anchor}"' in guide, f'{row["id"]} missing #{anchor}'
        listed[row['id']] = set(questions_for_row)
        coverage_ids.append(row['id'])
        for number in questions_for_row:
            assert isinstance(number, int) and 1 <= number <= len(questions), (row['id'], number)
            question = questions[number - 1]
            assert row['id'] in question['objectives'], (row['id'], question['id'])

    assert kinds == {'objective': 45, 'group': 8, 'fragment': 1}, kinds
    for index, question in enumerate(questions, 1):
        for objective in question['objectives']:
            assert objective in listed, (question['id'], objective)
            assert index in listed[objective], (question['id'], objective, index)

    table = markdown_question_map(guide)
    assert set(table) == set(listed), sorted(set(table) ^ set(listed))
    for coverage_id in coverage_ids:
        row_questions = coverage[coverage_ids.index(coverage_id)]['questions']
        assert table[coverage_id] == row_questions, (coverage_id, table[coverage_id], row_questions)

    for question in questions:
        assert question['prompt'] not in guide, question['id']

    checked = {}
    for item in checks:
        assert item.get('url'), item
        assert item.get('status') == 200, item.get('url')
        checked[item['url']] = item['status']
    for question in questions:
        assert question['source'] in checked, question['source']

    pack_text = guide + '\n' + (root / 'README.md').read_text() + '\n' + (base / 'template.html').read_text()
    pack_urls = set(re.findall(r'https://[^\s)\]>"\']+', pack_text))
    pack_urls.update(question['source'] for question in questions)
    missing = sorted(pack_urls - set(checked))
    assert not missing, missing

    assert '### 追加の演習問題（外部リソース）' in guide
    assert '要確認' in guide
    return questions, domains, coverage


if __name__ == '__main__':
    questions, domains, coverage = validate()
    print(
        f'OK {len(questions)} original questions; '
        f'{len(coverage)} coverage rows; '
        f'{len(domains)} mock-exam domains'
    )
