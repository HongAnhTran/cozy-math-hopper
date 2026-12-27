// Runs the question generator that ships inside index.html.
const { test } = require('node:test');
const assert = require('node:assert');
const { readFileSync } = require('node:fs');
const { join } = require('node:path');

const html = readFileSync(join(__dirname, '..', 'index.html'), 'utf8');
const from = html.indexOf('const rnd = (lo, hi)');
const to = html.indexOf('/* ===== 6.');
assert.ok(from > 0 && to > from, 'question generator not found in index.html');
const { makeProblem, makeChoices } = new Function(
  html.slice(from, to) + '\nreturn { makeProblem, makeChoices };')();

const N = 100000;
const solve = t => new Function('return ' + t.replaceAll('−', '-').replaceAll('×', '*').replaceAll(':', '/'))();
const range = { 1: [1, 20], 2: [5, 99], 3: [2, 81], 4: [1, 90] };

for (const zone of [1, 2, 3, 4]) {
  test(`zone ${zone}: ${N} questions are correct and cannot be gamed`, () => {
    let middle = 0;
    for (let i = 0; i < N; i++) {
      const p = makeProblem(zone), c = makeChoices(p), [lo, hi] = range[zone];
      assert.strictEqual(solve(p.text), p.ans, p.text);
      assert.ok(p.ans >= lo && p.ans <= hi, `${p.text} is out of range`);
      assert.strictEqual(new Set(c).size, 3, `${p.text} has duplicate choices`);
      assert.ok(c.includes(p.ans) && c.every(v => Number.isInteger(v) && v >= 0), `${p.text}: ${c}`);
      if ([...c].sort((a, b) => a - b)[1] === p.ans) middle++;
    }
    // "always pick the middle number" must not beat random guessing by much
    assert.ok(middle / N > 0.3 && middle / N < 0.4, `middle answer rate ${middle / N}`);
  });
}
