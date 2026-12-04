// Executes every simulator-executable test case and records actual results.
// Usage: node test-execution/run.js   (after: python tools/build.py --export)
const fs = require('fs');
const path = require('path');
const Policy = require('../simulator/policy.js');

const cases = JSON.parse(fs.readFileSync(path.join(__dirname, 'executable_cases.json'), 'utf8'));

function call(c) {
  const p = c.data, a = c.args;
  switch (c.fn) {
    case 'gracePeriodDays': return Policy.gracePeriodDays(a.mode);
    case 'deathBenefit': return Policy.deathBenefit(p, a);
    case 'maturityBenefit': return Policy.maturityBenefit(p, a.terminalBonus || 0);
    default: return Policy[c.fn](p);
  }
}

const results = cases.map(c => {
  let actual, status;
  try {
    actual = call(c);
    status = JSON.stringify(actual) === JSON.stringify(c.exp) ? 'Pass' : 'Fail';
  } catch (e) { actual = 'ERROR: ' + e.message; status = 'Fail'; }
  return { id: c.id, actual, status };
});

fs.writeFileSync(path.join(__dirname, 'results.json'), JSON.stringify(results, null, 2));
const passed = results.filter(r => r.status === 'Pass').length;
console.log(`Executed ${results.length} | Passed ${passed} | Failed ${results.length - passed}`);
results.filter(r => r.status === 'Fail').forEach(r => console.log('FAIL', r.id, JSON.stringify(r.actual)));
