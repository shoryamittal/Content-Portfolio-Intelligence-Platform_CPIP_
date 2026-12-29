// Run from the repository root with node --test tests/returns.test.cjs.
const { test } = require('node:test');
const assert = require('node:assert/strict');
const { readFileSync } = require('node:fs');
const { runInNewContext } = require('node:vm');
const source = readFileSync('dashboard/returns.js', 'utf8');
const { exampleCsv, genreReturns } = runInNewContext(source + '\n({exampleCsv, genreReturns})');
const header = 'genre_name,total_investment,total_revenue\n';

test('example and browser template agree on the portfolio return', () => {
  assert.equal(exampleCsv, readFileSync('examples/titles.csv', 'utf8'));
  assert.deepEqual([...genreReturns(exampleCsv)[0]], ['Drama', 2, '1000.00', '1100.00', '10.00%']);
});

test('handles quoted names, CRLF, fractions, negative returns, BOM and zero investment', () => {
  const rows = genreReturns('\ufeff' + header + '"A, ""B""",1.00,0.895\r\nZero,0,1\r\n');
  assert.deepEqual([...rows[0]], ['A, "B"', 1, '1.00', '0.90', '-10.50%']);
  assert.equal(rows[1][4], '—');
});

test('rejects malformed input instead of using partial totals', () => {
  for (const row of ['a,2', 'a,2,', 'a,2,NaN', 'a,-1,2', '"a,1,2', 'a,1,2,', ',1,2']) {
    assert.throws(() => genreReturns(exampleCsv + row));
  }
  assert.throws(() => genreReturns('genre_name,genre_name,total_revenue\na,1,2'));
});

test('reads the entire bundled scorecard', () => {
  const rows = genreReturns(readFileSync('data/analytics/content_performance_scorecard.csv', 'utf8'));
  assert.equal(rows.reduce((sum, row) => sum + row[1], 0), 50000);
});

const { assessDemoTitle, formatRoi } = runInNewContext(readFileSync('dashboard/demo_metrics.js', 'utf8') + '\n({assessDemoTitle, formatRoi})');

test('catalogue all-in ROI, browser decision and stored values agree for all 50 rows', () => {
  const catalog = JSON.parse(readFileSync('dashboard/catalog.json', 'utf8'));
  for (const title of catalog) {
    const result = assessDemoTitle(title);
    assert.equal(result.content_roi, title.content_roi);
    assert.equal(result.contribution_profit, title.contribution_profit);
    assert.equal(result.decision, title.decision);
    assert.equal(result.total_investment, title.total_content_cost + title.marketing_spend);
  }
  const inception = assessDemoTitle(catalog[0]);
  assert.equal(formatRoi(inception.content_roi, 2), '-19.62%');
  assert.equal(inception.total_investment, 244000000);
});

test('zero marketing is real zero; zero investment is unavailable; completion qualifies a renewal', () => {
  assert.equal(assessDemoTitle({total_content_cost:100, marketing_spend:0, total_revenue:200, average_completion_rate:80}).content_roi,1);
  assert.equal(assessDemoTitle({total_content_cost:100, marketing_spend:0, total_revenue:200, average_completion_rate:60}).decision, 'MONITOR');
  const zero = assessDemoTitle({total_content_cost:0, marketing_spend:0, total_revenue:200, average_completion_rate:80});
  assert.equal(formatRoi(zero.content_roi), '—');
  assert.equal(zero.decision, 'MONITOR');
});

test('title modal uses the all-in ROI and preserves an explicit zero marketing spend', () => {
  const elements = new Map();
  const document = {
    querySelector(selector) {
      if (!elements.has(selector)) elements.set(selector, {
        textContent:'', style:{}, classList:{add(){}}
      });
      return elements.get(selector);
    },
    addEventListener(){}
  };
  const code = readFileSync('dashboard/demo_metrics.js', 'utf8') + '\n' +
    readFileSync('dashboard/app.js', 'utf8') + '\n' +
    'STATE.catalog = [assessDemoTitle({content_id:1,title:"Case",content_type:"Movie",total_content_cost:100,production_budget:90,licensing_cost:10,marketing_spend:0,total_revenue:200,average_completion_rate:80})];openModal(1);';
  runInNewContext(code, {document,window:{},console});
  assert.equal(elements.get('#modalMarketing').textContent, '₹0');
  assert.equal(elements.get('#modalInvestment').textContent, '₹100');
  assert.equal(elements.get('#modalRoi').textContent,'100.0%');
  assert.equal(elements.get('#modalDecisionPill').textContent,'RENEW');
});
