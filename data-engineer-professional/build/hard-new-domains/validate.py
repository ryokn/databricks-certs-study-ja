"""Validate the 9-domain hard drill. Standard library only. No network.

Prints answer-position balance and option-length stats.
python3 build/hard-new-domains/validate.py
"""
import json
import statistics
from pathlib import Path

DOCS_PREFIX = 'https://docs.databricks.com/'
EXPECTED_COUNTS = {
    'code': 14,
    'ingestion': 7,
    'transform': 7,
    'monitor': 6,
    'performance': 9,
    'security': 5,
    'governance': 3,
    'deploy': 6,
    'model': 3,
}
EXPECTED_WEIGHTS = {
    'code': 23,
    'ingestion': 12,
    'transform': 12,
    'monitor': 10,
    'performance': 15,
    'security': 8,
    'governance': 5,
    'deploy': 10,
    'model': 5,
}
LETTERS = 'ABCD'


def load_json(path):
    return json.loads(Path(path).read_text())


def validate(base=None):
    base = Path(base) if base else Path(__file__).resolve().parent
    root = base.parent.parent
    questions = load_json(base / 'questions.json')
    domains = load_json(base / 'domains.json')
    guide = (root / 'databricks-de-professional-study-guide.md').read_text()
    readme = (root / 'README.md').read_text()

    assert list(domains) == list(EXPECTED_COUNTS), list(domains)
    assert [domains[key]['weight'] for key in domains] == list(EXPECTED_WEIGHTS.values())
    assert [domains[key]['section'] for key in domains] == list(range(1, 10))
    assert sum(item['weight'] for item in domains.values()) == 100
    for key, domain in domains.items():
        assert domain.get('name'), key

    assert isinstance(questions, list) and len(questions) == 60, len(questions)
    assert len({q['id'] for q in questions}) == 60
    prompts = []
    by_domain = {key: 0 for key in domains}
    positions = []
    per_set_positions = {n: [] for n in range(1, 7)}
    per_set_domains = {n: set() for n in range(1, 7)}
    correct_lengths = []
    incorrect_lengths = []
    correct_is_unique_longest = 0
    correct_is_unique_shortest = 0
    spread_offenders = []

    for index, question in enumerate(questions, 1):
        expected_id = f'HND-{index:02d}'
        assert question['id'] == expected_id, (question['id'], expected_id)
        expected_set = (index - 1) // 10 + 1
        assert question['set'] == expected_set, (question['id'], question['set'])
        assert question['domain'] in domains, question['id']
        by_domain[question['domain']] += 1
        per_set_domains[expected_set].add(question['domain'])
        assert question.get('original') is True, question['id']
        assert question.get('topic') and question.get('prompt') and question.get('explanation'), question['id']
        assert question['prompt'] not in prompts, question['id']
        prompts.append(question['prompt'])
        assert question['prompt'] not in guide, question['id']
        assert question['prompt'] not in readme, question['id']
        options = question['options']
        explanations = question['optionExplanations']
        assert len(options) == len(explanations) == 4, question['id']
        assert len(set(options)) == 4, question['id']
        assert all(options) and all(explanations), question['id']
        answer = question['answer']
        assert isinstance(answer, int) and 0 <= answer < 4, question['id']
        assert question['source'].startswith(DOCS_PREFIX), question['id']
        positions.append(answer)
        per_set_positions[expected_set].append(answer)
        lengths = [len(option) for option in options]
        correct_lengths.append(lengths[answer])
        incorrect_lengths.extend(length for i, length in enumerate(lengths) if i != answer)
        if lengths[answer] == max(lengths) and lengths.count(max(lengths)) == 1:
            correct_is_unique_longest += 1
        if lengths[answer] == min(lengths) and lengths.count(min(lengths)) == 1:
            correct_is_unique_shortest += 1
        if min(lengths) == 0 or max(lengths) / min(lengths) > 2.2:
            spread_offenders.append((question['id'], lengths))

    assert by_domain == EXPECTED_COUNTS, by_domain
    for set_number, names in per_set_domains.items():
        assert len(names) >= 6, (set_number, sorted(names))
        assert len(per_set_positions[set_number]) == 10
        counts = [per_set_positions[set_number].count(i) for i in range(4)]
        assert counts == [2, 3, 2, 3] or all(2 <= count <= 3 for count in counts), (set_number, counts)
        assert all(2 <= count <= 3 for count in counts), (set_number, counts)
    overall = [positions.count(i) for i in range(4)]
    assert overall == [15, 15, 15, 15], overall
    assert not spread_offenders, spread_offenders
    assert correct_is_unique_longest <= 15, correct_is_unique_longest
    correct_mean = statistics.mean(correct_lengths)
    incorrect_mean = statistics.mean(incorrect_lengths)
    assert correct_mean <= incorrect_mean * 1.12, (correct_mean, incorrect_mean)

    print('sets', {n: dict(zip(LETTERS, [per_set_positions[n].count(i) for i in range(4)])) for n in range(1, 7)})
    print('overall positions', dict(zip(LETTERS, overall)))
    print('domains', by_domain)
    print(
        'length mean correct/incorrect',
        round(correct_mean, 1),
        round(incorrect_mean, 1),
        'unique-longest',
        correct_is_unique_longest,
        'unique-shortest',
        correct_is_unique_shortest,
    )
    print('per-set domains', {n: len(names) for n, names in per_set_domains.items()})
    return questions, domains


if __name__ == '__main__':
    validate()
