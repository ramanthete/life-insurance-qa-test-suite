/*
 * Policy Servicing Simulator - calculation engine
 * Sample traditional (non-linked, participating) endowment product.
 * All rules are documented in docs/Business_Rules.md (BR-xx references below).
 * Sample rules for learning/testing only - not any insurer's actual product.
 */
(function (root) {
  const MODES = { Yearly: 1, 'Half-Yearly': 2, Quarterly: 4, Monthly: 12 };

  // BR-03: grace period - 15 days for monthly mode, 30 days for other modes
  function gracePeriodDays(mode) {
    if (!(mode in MODES)) throw new Error('Invalid premium mode: ' + mode);
    return mode === 'Monthly' ? 15 : 30;
  }

  // BR-06: GSV factor table (% of total premiums paid), by full policy years' premiums paid
  function gsvFactor(fullYearsPaid) {
    if (fullYearsPaid < 2) return 0;
    if (fullYearsPaid <= 3) return 30;
    if (fullYearsPaid <= 7) return 50;
    return 60;
  }

  function validate(p) {
    const errors = [];
    if (!(p.sumAssured >= 100000)) errors.push('Sum Assured must be at least 1,00,000');
    if (!(p.annualPremium > 0)) errors.push('Annual Premium must be greater than 0');
    if (!(Number.isInteger(p.term) && p.term >= 10 && p.term <= 30)) errors.push('Policy Term must be 10 to 30 years');
    if (!(Number.isInteger(p.fullYearsPaid) && p.fullYearsPaid >= 0 && p.fullYearsPaid <= p.term)) errors.push('Years Paid must be between 0 and Policy Term');
    if (!(p.mode in MODES)) errors.push('Invalid premium mode');
    if (p.vestedBonus < 0) errors.push('Vested Bonus cannot be negative');
    if (p.daysOverdue < 0) errors.push('Days Overdue cannot be negative');
    return errors;
  }

  // BR-04 / BR-05: policy status
  function policyStatus(p) {
    if (p.fullYearsPaid === p.term) return 'Fully Paid';
    if (p.daysOverdue === 0) return 'In Force';
    if (p.daysOverdue <= gracePeriodDays(p.mode)) return 'In Grace';
    return p.fullYearsPaid >= 2 ? 'Paid-Up' : 'Lapsed';
  }

  const totalPremiumsPaid = (p) => p.annualPremium * p.fullYearsPaid;

  // BR-05: Paid-up Sum Assured = SA x (premiums paid / premiums payable)
  function paidUpSumAssured(p) {
    if (p.fullYearsPaid < 2) return 0;
    return Math.round(p.sumAssured * p.fullYearsPaid / p.term);
  }

  // BR-06: Surrender value = GSV factor x total premiums paid (only after 2 full years)
  function surrenderValue(p) {
    return Math.round(gsvFactor(p.fullYearsPaid) * totalPremiumsPaid(p) / 100);
  }

  // BR-07: revival allowed within 5 years (1825 days) of first unpaid premium
  function revivalEligible(p) {
    const s = policyStatus(p);
    return (s === 'Lapsed' || s === 'Paid-Up') && p.daysOverdue <= 1825;
  }

  // BR-08 / BR-09: death claim
  function deathBenefit(p, opts = {}) {
    const paid = totalPremiumsPaid(p);
    if (opts.suicide && opts.policyMonths < 12) return Math.round(paid * 0.8); // BR-09
    const s = policyStatus(p);
    const inForceBenefit = Math.max(p.sumAssured, 10 * p.annualPremium, Math.round(1.05 * paid)) + p.vestedBonus;
    if (s === 'In Force' || s === 'Fully Paid') return inForceBenefit;
    if (s === 'In Grace') return inForceBenefit - Math.round(p.annualPremium / MODES[p.mode]);
    if (s === 'Paid-Up') return paidUpSumAssured(p) + p.vestedBonus;
    return 0; // Lapsed
  }

  // BR-10: maturity
  function maturityBenefit(p, terminalBonus = 0) {
    const s = policyStatus(p);
    if (s === 'Fully Paid') return p.sumAssured + p.vestedBonus + terminalBonus;
    if (s === 'Paid-Up') return paidUpSumAssured(p) + p.vestedBonus;
    return 0;
  }

  const api = { MODES, gracePeriodDays, gsvFactor, validate, policyStatus, totalPremiumsPaid,
    paidUpSumAssured, surrenderValue, revivalEligible, deathBenefit, maturityBenefit };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  else root.Policy = api;
})(this);
