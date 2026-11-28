"""Record checks for the Open Promise Ledger.

Run: python scripts/checks.py            (checks data/ against dictionary/schema.json)
     python scripts/checks.py --words    (also scans the project's own text for wording-rule words)

Exit code 0 means every check passed.
"""
import csv
import json
import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCHEMA = json.loads((ROOT / "dictionary" / "schema.json").read_text(encoding="utf-8"))

# Wording rule (Method, Appendix C). Stems catch derived forms.
WORD_STEMS = ["verif", "certif", "assur", "safe", "risk", "avoid", "recommend", "fail", "broke", "greenwash"]
# Words that contain a stem but are allowed: quoted reviewer terms are handled by skipping quotes.
WORD_EXEMPT_LINE = "never uses: verified, certified, assured, safe, risk, avoid, recommended, failed, broke, greenwashing"
PROJECT_TEXT = ["METHOD.md", "README.md", "docs"]
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def isin_ok(isin: str) -> bool:
    """ISO 6166 check digit (Luhn on the letters converted to numbers)."""
    if not re.fullmatch(r"[A-Z]{2}[A-Z0-9]{9}[0-9]", isin):
        return False
    digits = "".join(str(int(c, 36)) for c in isin[:-1])
    total = 0
    for i, ch in enumerate(reversed(digits)):
        n = int(ch)
        if i % 2 == 0:
            n *= 2
            if n > 9:
                n -= 9
        total += n
    return (10 - total % 10) % 10 == int(isin[-1])


def lei_ok(lei: str) -> bool:
    """ISO 17442 check digits (ISO 7064 MOD 97-10)."""
    if not re.fullmatch(r"[A-Z0-9]{18}[0-9]{2}", lei):
        return False
    return int("".join(str(int(c, 36)) for c in lei)) % 97 == 1


def date_ok(value: str) -> bool:
    if not DATE_RE.match(value):
        return False
    try:
        date.fromisoformat(value)
        return True
    except ValueError:
        return False


_THOUSAND = {"kt", "thousand tonnes", "thousand tons", "kilotonnes", "kilotons"}
_ONE = {"t", "tonnes", "tons", "tonne", "ton", "metric tonnes"}


def _scale(obs_unit: str, promise_unit: str) -> float:
    """Factor that puts a reported figure in the promise's unit, for unit pairs that differ
    only by a power of ten (thousand tonnes against tonnes). Any other pair is left as it is."""
    o, p = obs_unit.strip().lower().rstrip("."), promise_unit.strip().lower().rstrip(".")
    if o in _THOUSAND and p in _ONE:
        return 1000.0
    if o in _ONE and p in _THOUSAND:
        return 0.001
    return 1.0


def check_table(name: str, rows: list) -> list:
    spec = SCHEMA["tables"][name]["fields"]
    errors = []
    for n, row in enumerate(rows, start=2):
        extra = set(row) - set(spec)
        if extra:
            errors.append(f"{name} line {n}: unknown columns {sorted(extra)}")
        for field, rule in spec.items():
            value = (row.get(field) or "").strip()
            where = f"{name} line {n}, {field}"
            not_coded = name == "instruments" and (row.get("disposition") or "").strip() not in ("", "included")
            if rule.get("required") and not value:
                # An instrument that was screened out or whose documents were not obtained is listed
                # with its identifiers and disposition only (Method E.3); its other fields stay empty.
                if not (not_coded and field not in ("instrument_id", "isins", "group_key", "disposition")):
                    errors.append(f"{where}: required field is empty")
                continue
            if not value:
                continue
            if "codes" in rule and value not in rule["codes"]:
                errors.append(f"{where}: '{value}' is not an allowed code")
            if "codes_multi" in rule:
                bad = [v.strip() for v in value.split(";") if v.strip() and v.strip() not in rule["codes_multi"]]
                if bad:
                    errors.append(f"{where}: not allowed {bad}")
            if field.endswith("_date") or field in {"observation_date", "period_end", "retrieved", "status_date"}:
                if not date_ok(value):
                    errors.append(f"{where}: '{value}' is not a date YYYY-MM-DD")
            if field == "isins":
                for isin in value.split(";"):
                    if not isin_ok(isin.strip()):
                        errors.append(f"{where}: ISIN check digit fails for '{isin.strip()}'")
            if field.endswith("_lei") and not lei_ok(value):
                errors.append(f"{where}: LEI check digits fail for '{value}'")
    return errors


def check_rules(tables: dict) -> list:
    """Cross-table rules from the Method that a script can recompute."""
    errors = []
    promises = {r["promise_id"]: r for r in tables.get("promises", [])}
    instruments = {r["instrument_id"]: r for r in tables.get("instruments", [])}
    for n, link in enumerate(tables.get("links", []), start=2):
        where = f"links line {n}"
        p = promises.get(link.get("promise_id"))
        i = instruments.get(link.get("instrument_id"))
        if p is None:
            errors.append(f"{where}: promise_id not in promises")
            continue
        if i is None:
            errors.append(f"{where}: instrument_id not in instruments")
            continue
        status = link.get("status", "")
        basis = link.get("status_basis", "")
        # Rule 1: an ended instrument before the observation date.
        ended = i.get("state") in {"redeemed early", "matured", "exchanged", "in default"}
        if ended and i.get("state_date") and p.get("observation_date") and i["state_date"] < p["observation_date"]:
            if status != "Ended before observation date":
                errors.append(f"{where}: instrument ended before the observation date, so rule 1 applies")
            if link.get("consequence_taking_effect") != "not applicable: instrument ended before observation date":
                errors.append(f"{where}: consequence code must be 'not applicable: instrument ended before observation date' (E.10.2)")
        # Rule 3: not yet due.
        if p.get("observation_date") and link.get("status_date") and p["observation_date"] > link["status_date"]:
            if status not in {"Not yet due", "Ended before observation date", "Cannot be compared (promise)"}:
                errors.append(f"{where}: observation date is after the status date, so rule 3 applies")
        # Statements carry a quote and a statement basis.
        if status in {"Stated as reached", "Stated as not reached"}:
            if basis not in {"issuer statement", "reviewer statement"}:
                errors.append(f"{where}: a 'Stated as' label needs basis 'issuer statement' or 'reviewer statement'")
            if not link.get("statement_quote"):
                errors.append(f"{where}: a 'Stated as' label needs the statement quote")
        if status.startswith("Reported figure") and basis != "comparison of figures by the editor; no issuer statement found":
            errors.append(f"{where}: a comparison label needs the comparison basis")
        if status == "No report found by the editor" and "report not obtained" in link.get("flags", ""):
            errors.append(f"{where}: a report known but not obtained may never take 'No report found by the editor' (E.10.11)")
    for n, p in enumerate(tables.get("promises", []), start=2):
        if p.get("quote_language") and p["quote_language"] != "en" and not p.get("quote_translation_en"):
            errors.append(f"promises line {n}: non-English quote needs the English translation")
        if p.get("target_form") == "relative" and not p.get("baseline_period"):
            errors.append(f"promises line {n}: a relative target needs its baseline period")
        # Relative targets: the promised value is the signed change; a cut is negative with "at most".
        if p.get("target_form") == "relative" and _num(p.get("promised_value")) is not None:
            v = _num(p["promised_value"])
            if v < 0 and p.get("direction") != "at most":
                errors.append(f"promises line {n}: a negative relative target (a cut) needs direction 'at most'")
            if v > 0 and p.get("direction") == "at most":
                errors.append(f"promises line {n}: a positive relative target with 'at most' looks reversed; check the sign")
        if p.get("observation_date") and p.get("reporting_deadline") and p["reporting_deadline"] < p["observation_date"]:
            errors.append(f"promises line {n}: reporting deadline before the observation date")
        if p.get("reporting_deadline_basis") == "terms" and not p.get("reporting_deadline") and "deadline" not in p.get("flags", ""):
            errors.append(f"promises line {n}: basis 'terms' but no deadline date; give the date or flag why")
    for n, i in enumerate(tables.get("instruments", []), start=2):
        st, sd = i.get("state", ""), i.get("state_date", "")
        if st == "outstanding" and sd:
            errors.append(f"instruments line {n}: state_date is filled only where the instrument is not outstanding")
        if st and st != "outstanding" and not sd:
            errors.append(f"instruments line {n}: an ended instrument needs its state_date")
        iss, mat, call = i.get("issue_date", ""), i.get("maturity_date", ""), i.get("first_call_date", "")
        if iss and mat and mat <= iss:
            errors.append(f"instruments line {n}: maturity not after issue")
        if call and ((iss and call < iss) or (mat and call > mat)):
            errors.append(f"instruments line {n}: first call date outside issue to maturity")
        if st == "matured" and mat and sd and sd != mat:
            errors.append(f"instruments line {n}: matured on a date other than the maturity date; use 'redeemed early' or check")
    for n, o in enumerate(tables.get("observations", []), start=2):
        p = promises.get(o.get("promise_id"))
        if p is None:
            errors.append(f"observations line {n}: promise_id not in promises")
            continue
        basis, rel = o.get("publication_date_basis", ""), o.get("deadline_relation", "")
        pub, dl = o.get("publication_date", ""), p.get("reporting_deadline", "")
        if rel == "first dated evidence after the deadline" and basis == "earliest web-archive capture":
            errors.append(f"observations line {n}: a web capture alone gives 'cannot be established' (E.4)")
        if pub and dl and basis in {"date printed in the document", "regulated-filing timestamp"}:
            want = "dated on or before the deadline" if pub <= dl else "first dated evidence after the deadline"
            if rel != want:
                errors.append(f"observations line {n}: deadline_relation should be '{want}' ({pub} against {dl})")
        if pub and dl and basis == "earliest web-archive capture" and pub <= dl and rel != "dated on or before the deadline":
            errors.append(f"observations line {n}: a capture on or before the deadline gives 'dated on or before the deadline'")
        if o.get("period_end") and p.get("observation_date") and o["period_end"] != p["observation_date"] and not o.get("restates_observation_id"):
            errors.append(f"observations line {n}: period_end differs from the promise's observation date")
    # Comparison labels are recomputed from the figures.
    for n, link in enumerate(tables.get("links", []), start=2):
        status = link.get("status", "")
        if not status.startswith("Reported figure"):
            continue
        p = promises.get(link.get("promise_id"))
        obs = [o for o in tables.get("observations", []) if o.get("promise_id") == link.get("promise_id") and _num(o.get("reported_value")) is not None]
        if p is None or not obs or _num(p.get("promised_value")) is None:
            continue
        v, target = _num(obs[-1]["reported_value"]), _num(p["promised_value"])
        v *= _scale(obs[-1].get("reported_unit", ""), p.get("unit", ""))
        ok = {"at least": v >= target, "at most": v <= target, "equal": v == target}.get(p.get("direction"))
        want = "Reported figure reaches the promised value" if ok else "Reported figure does not reach the promised value"
        if ok is not None and status != want:
            errors.append(f"links line {n}: figures give '{want}'")
    return errors


def _num(x):
    try:
        return float(str(x).replace(",", ""))
    except (TypeError, ValueError):
        return None


def scan_words() -> list:
    hits = []
    files = []
    for item in PROJECT_TEXT:
        path = ROOT / item
        if path.is_dir():
            files += [f for f in path.rglob("*") if f.suffix in {".md", ".html", ".txt"}]
        elif path.exists():
            files.append(path)
    for f in files:
        for n, line in enumerate(f.read_text(encoding="utf-8").splitlines(), start=1):
            if WORD_EXEMPT_LINE in line:
                continue
            # Text inside straight double quotes is quotation and is skipped.
            unquoted = re.sub(r'"[^"]*"', "", line).lower()
            for stem in WORD_STEMS:
                for m in re.finditer(stem, unquoted):
                    start = m.start()
                    # whole-word start only (so "unsafe" counts, "safeguard" is caught too: reword it)
                    if start == 0 or not unquoted[start - 1].isalpha() or stem in {"safe"}:
                        hits.append(f"{f.relative_to(ROOT)}:{n}: '{stem}' in: {line.strip()[:90]}")
    return hits


DATA_DIR = ROOT / "data"


def load(name: str) -> list:
    path = DATA_DIR / f"{name}.csv"
    if not path.exists():
        return []
    with open(path, newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def main() -> int:
    global DATA_DIR
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if args:
        DATA_DIR = Path(args[0]).resolve()
        if not DATA_DIR.is_dir():
            print(f"not a folder: {DATA_DIR}")
            return 2
    print(f"checking {DATA_DIR}")
    tables = {name: load(name) for name in SCHEMA["tables"]}
    errors = []
    for name, rows in tables.items():
        errors += check_table(name, rows)
    errors += check_rules(tables)
    if "--words" in sys.argv:
        errors += scan_words()
    for e in errors:
        print(e)
    print(f"{len(errors)} problem(s) found." if errors else "All checks passed.")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
