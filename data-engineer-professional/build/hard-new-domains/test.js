// Node VM + minimal DOM harness for the 9-domain hard drill.
'use strict';
const fs = require('fs');
const vm = require('vm');
const assert = require('assert');
const path = require('path');

const base = __dirname;
const root = path.join(base, '..', '..');
const html = fs.readFileSync(path.join(root, 'databricks-de-professional-hard-new-domains.html'), 'utf8');
const guide = fs.readFileSync(path.join(root, 'databricks-de-professional-study-guide.md'), 'utf8');
const questions = JSON.parse(fs.readFileSync(path.join(base, 'questions.json'), 'utf8'));

assert.equal(questions.length, 60);
assert.equal(/<script\s+src=/i.test(html), false);
assert.equal(/<link\s+[^>]*rel=["']stylesheet["']/i.test(html), false);
assert.ok(html.includes('lang="ja"'));
assert.ok(html.includes('name="viewport"'));
assert.ok(html.includes('オリジナル'));
assert.equal(html.includes('__APP__'), false);
assert.equal(html.includes('__QUESTIONS__'), false);
for (const question of questions) {
  assert.equal(guide.includes(question.prompt), false, question.id);
  for (const option of question.options) assert.equal(guide.includes(option), false, question.id);
}

const scripts = [...html.matchAll(/<script>([\s\S]*?)<\/script>/g)];
assert.equal(scripts.length, 1);
const code = scripts[0][1];

function makeEnv(denied = false, store = shared) {
  const elements = {};
  const el = (id) => elements[id] || (elements[id] = {
    id,
    innerHTML: '',
    outerHTML: '',
    textContent: '',
    value: ['domain', 'filter'].includes(id) ? 'all' : '',
    listeners: {},
    addEventListener(type, fn) { this.listeners[type] = fn; },
    querySelector() { return null; },
    querySelectorAll() { return []; },
  });
  const context = {
    document: {
      getElementById: el,
      createElement() { return { click() {} }; },
    },
    localStorage: {
      getItem(key) { if (denied) throw Error('denied'); return store[key] || null; },
      setItem(key, value) { if (denied) throw Error('denied'); store[key] = value; },
    },
    confirm: () => true,
    Blob,
    URL: { createObjectURL: () => 'blob:test', revokeObjectURL: () => {} },
    Date,
    console,
  };
  vm.createContext(context);
  vm.runInContext(code, context);
  return { context, elements, run: (source) => vm.runInContext(source, context) };
}

const shared = {};
const e = makeEnv();
const r = e.run;
assert.equal(r('QUESTIONS.length'), 60);
assert.equal(r('currentSet()'), 'all');
assert.equal(r('calculateScore(state).total'), 60);
assert.equal(r('calculateScore(state).selected'), 0);
assert.equal(e.elements.progress.max, 60);
assert.equal(r('grade("HND-01")'), false);
assert.equal(r('selectAnswer("HND-01", 99)'), false);
assert.equal(e.elements.questions.innerHTML.includes('class="explanation"'), false);

const embedded = JSON.parse(r('JSON.stringify(QUESTIONS)'));
assert.deepEqual(embedded.map((question) => question.answer), questions.map((question) => question.answer));

let choices = 0;
for (const question of embedded) {
  for (let answer = 0; answer < 4; answer++) {
    e.elements.questions.listeners.change({
      target: { matches: () => true, name: question.id, value: String(answer), closest: () => null },
    });
    assert.equal(r(`Boolean(state.graded['${question.id}'])`), false);
    e.elements.questions.listeners.click({ target: { closest: () => ({ dataset: { grade: question.id } }) } });
    const card = e.elements[question.id].outerHTML;
    assert.ok(card.includes('class="explanation"'), question.id);
    assert.ok(card.includes(answer === question.answer ? '✓ 正解' : '✗ 不正解'), question.id);
    choices++;
  }
}
assert.equal(choices, 240);

r('state=freshState(); QUESTIONS.forEach(q=>selectAnswer(q.id,q.answer));');
e.elements.gradeall.listeners.click();
assert.equal(r('calculateScore(state).correct'), 60);
assert.ok(e.elements.summary.textContent.includes('正解 60/60'));
assert.ok(e.elements.setsummary.textContent.includes('セット1 10/10'));
assert.ok(e.elements.setsummary.textContent.includes('セット6 10/10'));

e.elements.setpick.value = '1';
e.elements.setpick.listeners.change();
assert.equal(r('universe().length'), 10);
assert.equal(e.elements.visiblecount.textContent, '表示 10/10問');
assert.equal(r('calculateScore(state).total'), 10);
assert.equal(r('calculateScore(state).correct'), 10);
e.elements.filter.value = 'wrong';
e.elements.filter.listeners.change();
assert.equal(e.elements.visiblecount.textContent, '表示 0/10問');
e.elements.filter.value = 'all';
e.elements.domain.value = 'code';
e.elements.domain.listeners.change();
const setOneCode = questions.filter((question) => question.set === 1 && question.domain === 'code').length;
assert.equal(e.elements.visiblecount.textContent, `表示 ${setOneCode}/10問`);

e.elements.setpick.value = '';
e.elements.domain.value = 'all';
e.elements.filter.value = 'unanswered';
e.elements.filter.listeners.change();
assert.equal(e.elements.visiblecount.textContent, '表示 0/60問');

r('state=freshState(); persist();');
r('QUESTIONS.filter(q=>q.set===1).forEach(q=>selectAnswer(q.id,q.answer));');
e.elements.setpick.value = '1';
e.elements.gradeall.listeners.click();
assert.equal(r('calculateScore(state, QUESTIONS.filter(q=>q.set===1)).correct'), 10);
assert.equal(r('calculateScore(state, QUESTIONS.filter(q=>q.set===2)).graded'), 0);

const reloaded = makeEnv();
assert.equal(reloaded.run('QUESTIONS.filter(q=>q.set===1 && state.graded[q.id]).length'), 10);
assert.equal(reloaded.run('STORAGE_KEY'), 'dep-study-ja-hard-new-domains-20261130-v2');

e.context.confirm = () => false;
e.elements.reset.listeners.click();
assert.equal(r('calculateScore(state, QUESTIONS).graded'), 10);
e.context.confirm = () => true;
e.elements.reset.listeners.click();
assert.equal(r('calculateScore(state, QUESTIONS).selected'), 0);

const blocked = makeEnv(true, {});
assert.ok(blocked.elements.storage.textContent.includes('利用できません'));

console.log('PASS: 60 questions, 240 option checks, set filter, grade-all scope, storage key, reset.');
