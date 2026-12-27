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
