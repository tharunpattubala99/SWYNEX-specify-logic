"""Build the truth table and run validation. Python 3, standard library only."""
import csv, itertools, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
IN, OUT = ROOT / "input", ROOT / "output"
FIELDS = ["reset", "enable", "input_a", "input_b"]
log = []

def say(line):
    print(line); log.append(line)

def model(row):
    """Value the output takes after the next rising clock edge."""
    for f in FIELDS:
        v = row.get(f, "")
        if v == "":
            raise ValueError(f"missing value in {f}")
        if v not in ("0", "1"):
            raise ValueError(f"{f}={v} is not 0 or 1")
    r, e, a, b = (int(row[f]) for f in FIELDS)
    return int((not r) and e and a and b)

def observe(row):
    try:
        return str(model(row))
    except ValueError as err:
        return f"REJECTED: {err}"

rows = list(csv.DictReader(open(IN / "practice-data.csv", newline="")))

with open(OUT / "truth-table.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(FIELDS + ["output"])
    for bits in itertools.product("01", repeat=4):
        w.writerow(list(bits) + [model(dict(zip(FIELDS, bits)))])

say("== Full comparison with practice-data.csv ==")
passed = 0
for row in rows:
    got = observe(row); ok = got == row["expected_output"]; passed += ok
    say(f"{row['case_id']} " + " ".join(f"{k}={row[k]}" for k in FIELDS)
        + f" expected={row['expected_output']} observed={got} {'PASS' if ok else 'FAIL'}")
covered = len({tuple(r[k] for k in FIELDS) for r in rows})
say(f"{passed}/{len(rows)} rows pass; {covered}/16 input combinations covered")

base = next(r for r in rows if r["case_id"] == "T08")
cases = [
    ("T01", "Normal input", base, "1"),
    ("T02", "Missing or empty input", {**base, "input_a": ""},
     "REJECTED: missing value in input_a"),
    ("T03", "Constraint violation", {**base, "input_a": "2"},
     "REJECTED: input_a=2 is not 0 or 1"),
]
say("== Validation cases (T02 and T03 are synthetic, derived from practice row T08) ==")
with open(OUT / "validation-results.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["test_id", "test_case", "expected", "observed", "pass_fail", "evidence"])
    for tid, name, row, exp in cases:
        got = observe(row); res = "PASS" if got == exp else "FAIL"
        inputs = " ".join(f"{k}={row[k]!r}" for k in FIELDS)
        say(f"{tid} [{name}] {inputs} expected={exp} observed={got} {res}")
        w.writerow([tid, name, exp, got, res, f"output/run-log.txt line starting '{tid} [' "])

(OUT / "run-log.txt").write_text("\n".join(log) + "\n")
