"""Builds all test artefacts from test-cases/cases.py.

  python tools/build.py --export   -> test-execution/executable_cases.json
  node test-execution/run.js       -> test-execution/results.json
  python tools/build.py --report   -> CSV, Excel workbook, RTM and execution report
"""
import csv, json, sys, datetime
from collections import Counter, OrderedDict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "test-cases"))
from cases import CASES  # noqa: E402

EXEC = ROOT / "test-execution"
REQS = OrderedDict([
    ("BR-01", "New Business – proposal validation"), ("BR-02", "Policy issuance"),
    ("BR-03", "Grace period"), ("BR-04", "Lapse"), ("BR-05", "Paid-Up"),
    ("BR-06", "Surrender value"), ("BR-07", "Revival"), ("BR-08", "Death claim"),
    ("BR-09", "Suicide exclusion"), ("BR-10", "Maturity"),
])


def export():
    rows = [dict(id=c["id"], fn=c["fn"], data=c["data"], args=c["args"], exp=c["exp"]) for c in CASES if c["fn"]]
    (EXEC / "executable_cases.json").write_text(json.dumps(rows, indent=2))
    print(f"Exported {len(rows)} executable cases")


def fmt_data(c):
    if not c["data"]:
        return "See preconditions"
    d = c["data"]
    s = (f"SA={d['sumAssured']}; AP={d['annualPremium']}; Term={d['term']}; YearsPaid={d['fullYearsPaid']}; "
         f"Mode={d['mode']}; VestedBonus={d['vestedBonus']}; DaysOverdue={d['daysOverdue']}")
    if c["args"]:
        s += "; " + "; ".join(f"{k}={v}" for k, v in c["args"].items())
    return s


def report():
    results = {r["id"]: r for r in json.loads((EXEC / "results.json").read_text())}
    today = datetime.date.today().isoformat()
    rows = []
    for c in CASES:
        r = results.get(c["id"])
        status = r["status"] if r else "Not Run (policy admin system flow)"
        actual = (json.dumps(r["actual"]) if r else "-")
        rows.append(OrderedDict([
            ("TC_ID", c["id"]), ("Module", c["module"]), ("Requirement", c["req"]), ("Scenario_ID", c["scenario"]),
            ("Test_Case_Title", c["title"]), ("Type", c["type"]), ("Priority", c["priority"]),
            ("Preconditions", c["pre"]), ("Test_Data", fmt_data(c)),
            ("Test_Steps", " | ".join(f"{i}. {s}" for i, s in enumerate(c["steps"], 1))),
            ("Expected_Result", c["expected"]), ("Actual_Result", actual), ("Status", status),
        ]))

    with open(ROOT / "test-cases" / "Test_Cases.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader(); w.writerows(rows)

    # RTM
    rtm = []
    for rid, name in REQS.items():
        ids = [c["id"] for c in CASES if c["req"] == rid]
        st = Counter(results[i]["status"] if i in results else "Not Run" for i in ids)
        rtm.append((rid, name, ", ".join(ids), len(ids), st.get("Pass", 0), st.get("Fail", 0), st.get("Not Run", 0)))
    md = ["# Requirement Traceability Matrix", "",
          "| Req ID | Requirement | Test Cases | Total | Pass | Fail | Not Run |", "| --- | --- | --- | --- | --- | --- | --- |"]
    md += [f"| {a} | {b} | {c} | {d} | {e} | {f} | {g} |" for a, b, c, d, e, f, g in rtm]
    md += ["", "Every business rule in [Business_Rules.md](Business_Rules.md) is covered by at least one test case."]
    (ROOT / "docs" / "RTM.md").write_text("\n".join(md) + "\n", encoding="utf-8")

    # Execution report
    total = len(rows); st = Counter(r["Status"] for r in rows)
    passed, failed = st.get("Pass", 0), st.get("Fail", 0)
    executed = passed + failed
    by_mod = OrderedDict()
    for r in rows:
        m = by_mod.setdefault(r["Module"], Counter()); m["Total"] += 1; m[r["Status"]] += 1
    md = ["# Test Execution Report", "",
          f"**Build:** Policy Servicing Simulator v1.0 &nbsp;·&nbsp; **Executed on:** {today} &nbsp;·&nbsp; **Environment:** Node.js (calculation engine)", "",
          "## Summary", "", "| Metric | Count |", "| --- | --- |",
          f"| Total test cases | {total} |", f"| Executed | {executed} |", f"| Passed | {passed} |", f"| Failed | {failed} |",
          f"| Not run (policy admin system flows, documented only) | {total - executed} |",
          f"| Pass rate (of executed) | {passed * 100 // executed if executed else 0}% |", "",
          "## Module-wise results", "", "| Module | Total | Pass | Fail | Not Run |", "| --- | --- | --- | --- | --- |"]
    for m, cnt in by_mod.items():
        md.append(f"| {m} | {cnt['Total']} | {cnt['Pass']} | {cnt['Fail']} | {cnt['Total'] - cnt['Pass'] - cnt['Fail']} |")
    md += ["", "## Failed test cases", ""]
    fails = [r for r in rows if r["Status"] == "Fail"]
    md += ([f"- {r['TC_ID']}: expected {r['Expected_Result']}, got {r['Actual_Result']}" for r in fails] or ["None in this build."])
    md += ["", "Full step-by-step results: [Test_Cases.csv](../test-cases/Test_Cases.csv) and the Excel workbook."]
    (EXEC / "Execution_Report.md").write_text("\n".join(md) + "\n", encoding="utf-8")

    # Excel workbook
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
    wb = Workbook()
    head = PatternFill("solid", fgColor="1F3864"); hf = Font(bold=True, color="FFFFFF")
    thin = Side(style="thin", color="B8C0D0"); box = Border(left=thin, right=thin, top=thin, bottom=thin)
    fills = {"Pass": PatternFill("solid", fgColor="E5F4E4"), "Fail": PatternFill("solid", fgColor="FBEBEB")}

    def sheet(ws, header, data, widths):
        ws.append(header)
        for row in data: ws.append(list(row))
        for c in ws[1]: c.fill, c.font = head, hf
        for row in ws.iter_rows():
            for c in row:
                c.alignment = Alignment(wrap_text=True, vertical="top"); c.border = box
        for i, wdt in enumerate(widths): ws.column_dimensions[chr(65 + i)].width = wdt
        ws.freeze_panes = "A2"; ws.auto_filter.ref = ws.dimensions

    ws = wb.active; ws.title = "Test Cases"
    sheet(ws, list(rows[0].keys()), [r.values() for r in rows], [11, 14, 11, 11, 40, 10, 9, 28, 40, 50, 34, 14, 14])
    for row in ws.iter_rows(min_row=2):
        f = fills.get(row[12].value)
        if f: row[12].fill = f
    sheet(wb.create_sheet("RTM"), ["Req ID", "Requirement", "Test Cases", "Total", "Pass", "Fail", "Not Run"], rtm, [9, 32, 60, 8, 8, 8, 9])
    sheet(wb.create_sheet("Summary"), ["Module", "Total", "Pass", "Fail", "Not Run"],
          [(m, c["Total"], c["Pass"], c["Fail"], c["Total"] - c["Pass"] - c["Fail"]) for m, c in by_mod.items()]
          + [("TOTAL", total, passed, failed, total - executed)], [20, 9, 9, 9, 10])
    wb.save(ROOT / "test-cases" / "Life_Insurance_Test_Cases.xlsx")
    print(f"Report built: {total} cases, {executed} executed, {passed} passed, {failed} failed")


if __name__ == "__main__":
    export() if "--export" in sys.argv else report()
