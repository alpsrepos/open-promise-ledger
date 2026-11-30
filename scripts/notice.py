"""Draft the issuer notice (Method Appendix C) from a record folder.

Usage: python scripts/notice.py RECORD_DIR PUBLICATION_DATE [REPLY_BY_DATE] > notice.md

The fixed text is copied from METHOD.md at run time, so the notice always carries the text
in force. The editor reads every notice before it is sent; nothing is sent by this script.
"""
import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def fixed_text():
    method = (ROOT / "METHOD.md").read_text(encoding="utf-8")
    m = re.search(r'\*\*Notice\.\*\*.*?It states: "(.*?)" One reminder', method, re.S)
    if not m:
        sys.exit("fixed notice text not found in METHOD.md")
    return m.group(1)


def read(path):
    with open(path, encoding="utf-8") as f:
        return list(csv.DictReader(f))


SUB = str.maketrans("\u2080\u2081\u2082\u2083\u2084\u2085\u2086\u2087\u2088\u2089", "0123456789")
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
          "November", "December"]
TERMS_TYPES = {"final terms", "prospectus"}


def norm(t):
    return re.sub(r"[^a-z0-9]", "", (t or "").translate(SUB).lower())


def own_terms_source(i, src):
    """Source (final terms or prospectus) that is the instrument's own terms, matched by ISIN or maturity date."""
    isins = [x.strip() for x in i["isins"].split(";") if x.strip()]
    due = ""
    m = re.fullmatch(r"(\d{4})-(\d{2})-(\d{2})", i.get("maturity_date", ""))
    if m:
        due = f"due {int(m.group(3))} {MONTHS[int(m.group(2)) - 1]} {m.group(1)}"
    for sid, r in src.items():
        if r.get("doc_type") not in TERMS_TYPES:
            continue
        if any(x in r.get("title", "") or x in r.get("url", "") for x in isins) or (due and due in r.get("title", "")):
            return sid
    return ""


def own_page(record, quote, sid):
    """Page of the quote in source sid, when the record's notes give it (conditions.md, NOTES.md)."""
    tail = norm(quote)[-60:]
    if len(tail) < 30:
        return ""
    for name in ("conditions.md", "NOTES.md"):
        f = record / name
        if not f.exists():
            continue
        for line in f.read_text(encoding="utf-8").splitlines():
            if tail in norm(line):
                for a, pg in re.findall(r"(S-\d+)\s*p(?:\.|age)?\s*(\d+)", line):
                    if a == sid:
                        return pg
    return ""


def statement_page(l, obs, sid):
    """Page of the statement relied on: link field, a page named in an observation's statement_text, or the page of the matching observation row."""
    if l.get("statement_page"):
        return l["statement_page"]
    rows = [o for o in obs if o["promise_id"] == l["promise_id"] and o["source_id"] == sid and o.get("statement_text")]
    for o in rows:
        m = re.search(re.escape(sid) + r"[, ]+p(?:age|\.)?\s*(\d+)", o["statement_text"])
        if m:
            return m.group(1)
    q = norm(l.get("statement_quote", ""))
    for o in rows:
        t = norm(o["statement_text"])
        if q and t and (q[:12] in t or t[:12] in q or t in q or q in t):
            return o["page"]
    return ""


def strip_unit(value, unit):
    """Unit text to print after the value, without repeating what the value already carries."""
    if not unit or unit.startswith("not found"):
        return ""
    v = value.strip().lower()
    u = unit.strip()
    if v.endswith(u.lower()):
        return ""
    if v.endswith("%"):
        u = re.sub(r"^(%|per cent\.?)\s*", "", u, flags=re.I)
    return " " + u if u else ""


INTERNAL_REF = re.compile(r"(?:\s*\b[Ss]ee\s+)?(?<![\w/.-])(?:[\w.-]+/)*[\w.-]+\.(?:md|csv|py|json|txt|xlsx)\b\.?")
WORDING = [("found within the document pack", "found in the documents read"),
           ("within the document pack", "in the documents read"),
           ("the document pack", "the documents read")]


WORDING += [("assurance dated", "report dated")]
# Names taken from the issuers' terms and documents. The wording rule exempts quotations only, so a name
# in our own sentence is put in double quotes, as a quoted name (longest first).
TERM_NAMES = ["Baseline Assurance Report", "Verification Assurance Report", "Assurance Report", "External Verifier",
              "site safety and security equipment"]
TERM_RE = re.compile("|".join(r"\b" + re.escape(x) + r"\b" for x in TERM_NAMES))


def quote_names(text):
    """Put the issuers' defined terms in double quotes where they stand outside a quotation."""
    parts = re.split(r'("[^"]*")', text)
    return "".join(x if x.startswith('"') and x.endswith('"') and len(x) > 1 else TERM_RE.sub(lambda m: '"' + m.group(0) + '"', x)
                   for x in parts)


def clean(text):
    """Issuer-facing wording of a record text: no references to internal files, no internal jargon,
    no wording-rule word of our own (E: wording rule), issuers' terms in double quotes."""
    text = INTERNAL_REF.sub("", text or "")
    text = re.sub(r"\s*\(\s*\)", "", text)
    for a, b in WORDING:
        text = text.replace(a, b)
    return quote_names(re.sub(r"\s{2,}", " ", text).strip())


def quote_text(text):
    """A quotation of text in double quotes; double quotes inside it become single quotes, so none is doubled."""
    return '"' + (text or "").strip().replace('"', "'") + '"'


STEMS = r"(?:verif|certif|assur|safe|risk|avoid|recommend|fail|broke|greenwash)"
AUDIT = [(r"[\w.-]+\.(?:md|csv|py|json|txt|xlsx)\b", "internal file name"), (r"document pack", "jargon"),
         (r"\b" + STEMS + r"\w*", "wording-rule word or derived form"),
         (r"\u2014", "em dash"), (r"(?<![\w-])[PIL]-\d+\b", "internal id"), (r"\bO-P-[0-9A-Z]{8,}(?:-[\w]+)*", "internal observation id"),
         (r"(?<![\w-])[PIL]-[0-9A-Z]{8,}(?:-[\w]+)*", "internal record id")]


def audit(lines):
    """Warn on stderr about wording problems outside quotations (the Method's wording rule covers derived forms
    too); the notice itself is not changed. Returns the number of warnings."""
    n = 0
    for ln in lines:
        if ln.startswith("- S-") or ln.startswith("Sources cited above"):
            continue
        bare = re.sub(r'"[^"]*"|\u201c[^\u201d]*\u201d', "", ln)
        for pat, what in AUDIT:
            for m in re.finditer(pat, bare, re.I):
                n += 1
                print(f"warning: {what} outside quotation: {m.group(0)!r} in: {ln[:70]}", file=sys.stderr)
    return n


def main(record, pub, reply_by=""):
    inst = {r["instrument_id"]: r for r in read(record / "instruments.csv")}
    prom = {r["promise_id"]: r for r in read(record / "promises.csv")}
    obs = read(record / "observations.csv")
    links = read(record / "links.csv")
    name = next(iter(inst.values()))["issuer_name_terms"]
    out = [f"Subject: Open Promise Ledger: lines on {name} before publication on {pub}", "",
           "Dear Investor Relations team,", "",
           "The Open Promise Ledger (openpromise.org) is a free, non-commercial research record of the targets "
           "in sustainability-linked bonds and of what issuers later reported. The lines below concern your bonds. "
           f"They are planned for publication on {pub}.", "", fixed_text(), ""]
    if reply_by:
        out += [f"Replies received by {reply_by} are published with the lines.", ""]
    src = {r["source_id"]: r for r in read(record / "sources.csv")} if (record / "sources.csv").exists() else {}
    used = set()
    def cite(sid, page=""):
        used.add(sid)
        return f"{sid}, page {page}" if page else sid
    plain = {"stated as applied": "the issuer states that the consequence has taken effect",
             "announced": "the issuer has announced how the consequence in the terms applies; the record does not yet show it as taken effect",
             "not triggered": "no consequence applies"}
    for n, l in enumerate(links, start=1):
        i, p = inst[l["instrument_id"]], prom[l["promise_id"]]
        flags = [x.strip() for x in (p.get("flags", "") + ";" + l.get("flags", "") + ";" + i.get("flags", "")).split(";") if x.strip()]
        translated = "read via machine translation" in flags
        shared = sum(1 for x in links if x["promise_id"] == p["promise_id"]) > 1
        qsid, qpage = p["quote_source_id"], p["quote_page"]
        not_terms = "target not read in terms" in flags
        mine = own_terms_source(i, src)
        if shared and not not_terms and mine and mine != qsid:
            pg = own_page(record, p["quote_original"], mine)
            if pg:
                qsid, qpage = mine, pg
        tail = ""
        if not_terms:
            tail = ("; the same target applies to more than one bond, and the quote is from that document, not the terms of any of them"
                    if shared else "; the quote is from that document, not the terms")
        elif shared:
            owners = {own_terms_source(inst[x["instrument_id"]], src) for x in links if x["promise_id"] == p["promise_id"]}
            if qsid == mine:
                tail = "; the same target applies to more than one bond, and the source shown is the terms of this bond"
            elif qsid in owners:
                tail = "; the same target applies to more than one bond, and the source shown is the terms of another of them"
            else:
                tail = "; the same target applies to more than one bond"
        out += [f"Line {n}. Bond {i['isins'].replace(';', ', ')}" + (" (checked through the AI's translation)" if translated else ""),
                f"- Target as quoted: \"{p['quote_original']}\" ({cite(qsid, qpage)})" + tail]
        if p.get("quote_translation_en") and p.get("quote_language", "en") != "en":
            out.append(f"- Translation (AI, checked): {quote_text(p['quote_translation_en'])}")
        if p['reporting_deadline']:
            dl = p['reporting_deadline']
            if p.get('reporting_deadline_basis'):
                dl += f" (basis: {p['reporting_deadline_basis']})"
        elif p.get('reporting_deadline_basis'):
            dl = f"no date in the record (basis: {p['reporting_deadline_basis']})"
        else:
            dl = 'none in the terms'
        od = p['observation_date'] + (f" (the terms' wording: {p['observation_label_terms']})" if p.get('observation_label_terms') else "")
        out.append(f"- Observation date: {od}; reporting deadline: {dl}")
        if p.get("change_history"):
            out.append("- Changed after issue: " + clean(" ".join(p["change_history"].split())))
        for o in [o for o in obs if o["promise_id"] == p["promise_id"]]:
            unit = strip_unit(o["reported_value"], o["reported_unit"])
            label = "; ".join(x for x in [clean(o.get("reported_perimeter", "")), ("period to " + o["period_end"]) if o.get("period_end") else ""] if x and not x.startswith("not found"))
            if o["reported_value"] and not o["reported_value"].startswith("not found"):
                out.append(f"- Reported{' (' + label + ')' if label else ''}: {o['reported_value']}{unit} ({cite(o['source_id'], o['page'])})")
            else:
                out.append(f"- Document read, no figure for this target given ({cite(o['source_id'], o['page'])})")
        out.append(f"- Status in the record: {l['status']} (basis: {clean(l['status_basis'])})")
        if l.get("statement_quote"):
            out.append(f"- Statement relied on: \"{l['statement_quote']}\" ({cite(l['statement_source_id'], statement_page(l, obs, l['statement_source_id']))})")
        c = l['consequence_taking_effect']
        note = plain.get(c, "")
        if c == "announced" and l["status"].startswith("Stated as reached"):
            note = ("this target is reached; the terms tie the consequence to more than one target, "
                    "and the issuer has announced how it applies")
        out.append(f"- Consequence in the record: {c}" + (f" ({note})" if note else ""))
        public = {"changed outside the terms' clause", "statement and figures differ", "preliminary terms"}
        shown = list(dict.fromkeys(x for x in flags if x in public))
        if shown:
            out.append("- Notes in the record: " + "; ".join(shown))
        out.append("")
    used |= set(re.findall(r"\bS-\d+\b", "\n".join(out)))
    if src:
        out.append("Sources cited above:")
        for sid in sorted(used, key=lambda x: int(x.split("-")[1]) if x.split("-")[-1].isdigit() else 0):
            r = src.get(sid, {})
            out.append(f"- {sid}: {r.get('title', 'not in sources')}" + (f", {r['url']}" if r.get("url") else ""))
        out.append("")
    out += ["Kind regards,", "Ismet Alp Ceylan", "Editor, Open Promise Ledger", "openpromise.org"]
    audit(out)
    return "\n".join(out)


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    print(main(Path(sys.argv[1]), sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else ""))
