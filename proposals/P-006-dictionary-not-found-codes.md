# Proposal P-006: "not found" code for reviewer LEIs, and a definition of the TDM codes

Status: public proposal, revision 2, posted 29 November 2026. Comment period: 14 days, comments until 13 December 2026. Comments: editor@openpromise.org or an issue on the GitHub repository.

## Why
1. `publisher_lei` (sources) is required, and `scripts/checks.py` rejects a value in a field ending "_lei" that does not pass the ISO 17442 check digits. Where a named reviewer has no LEI in GLEIF, staff must leave it empty (an error) or invent a value. As of 29 November 2026 two cases have a GLEIF search on file: Grant Thornton Greece (logged GLEIF search: 42 hits for "Grant Thornton", none registered in Greece). That entry has no date and no saved-copy hash, so both must be added, by repeating the search if needed, before the code is applied. The other case is "DNV Business Assurance Norway AS", named in Odfjell's DNV documents: a separate Norwegian company (organisation number 959 627 606) from DNV AS (549300PTOBLL508Z5444, used for Wallenius), with 0 GLEIF records by organisation number and by legal name on 29 November 2026; a saved copy of both answers must be added before the code is applied. For ISS Corporate Solutions one search for "ISS-Corporate" was logged with 0 hits, but other ISS entities with LEIs exist, so the signing entity must be matched first; the 0 hits are not a miss. KPMG France and V.E are not yet searched; each is searched before the code is used.
2. `tdm_reservation` (sources) has five codes, but the dictionary gives only one line of description. The rules of 27 and 28 November 2026 set what counts as a reservation; the field text should say so.

## Proposed change
**1. LEI code.** A new allowed value for `publisher_lei`: `LEI not found`. It may be used only after a GLEIF search by name and country (the reviewer's country of registration, and the group name for a local member firm) finds no matching entity. The search is logged with date, search terms, number of hits and a saved copy of the result page with its SHA-256 hash. A found LEI is entered as normal. It is not allowed in `issuer_lei`, `guarantor_lei` or `reporting_entity_lei`; if P-002 is adopted, its new `external_reviewer_lei` fields would take the same exception.

The value is an exception in `checks.py`, described in `desc`, not a `codes` list (which would reject real LEIs).

**Combined files.** `sources` has one `publisher_lei` and no reviewer-name field. Where a file combines the issuer's report and a reviewer's opinion (Verallia S-6 and S-7 with BM&A), the issuer's LEI stays and the reviewer's is not recorded; the code is never used for such a file, so BM&A is not a case for it. For a reviewer's own document the name is in the title and the search log. Open question for comment: whether such files need a reviewer-name or reviewer-LEI field. No field is proposed here.

**2. TDM codes.** No code is added. The `tdm_reservation` text defines the existing values against each other:
- empty: not allowed in a finished record (the field is required, so `checks.py` reports an error); it means the website terms check is not done, and the source may not be sent to the AI.
- "none found": the check was done and nothing relevant was found.
- "notice recorded, not a reservation": something was found and recorded that the rule below says is not a reservation; the source may go to the AI.
- "reservation found: not sent to AI": a reservation was found, logged with its text; the source is not sent.
- "click-through: not sent to AI": a handling code, not a reservation finding. A click-through or access gate that the check cannot pass without accepting terms the editor has not accepted, so the file is not obtained for the AI. A securities-law click-through that is only recorded gets "notice recorded, not a reservation".
- "third-party copy restricted: not used": a handling code for a copy hosted by a third party whose own terms restrict it, where the issuer publishes the same document; the issuer's copy is used instead (decision of 27 November 2026).

The rule (editor, 28 November 2026, P-001): a reservation is an express naming of text and data mining, automated access or AI use (including AI input), in the terms or in a machine-readable signal (robots.txt, a TDMRep file). Technical blocking of automated access is also a reservation, as P-001 keeps it. A general limit on reproduction, storage or personal use, a signal that refuses only AI training, and a copyright notice alone are not reservations. Securities-law click-throughs are recorded and are not reservations, under the decision of 27 November 2026 (Method E.6). If P-001 is adopted, E.6 reads as the rule above; until then E.6 still says "prohibit downloading or storing".

## Scripts and files that change
- `scripts/checks.py`: in `check_table`, skip `lei_ok` for `publisher_lei` when the value is exactly `LEI not found`; `tests/test_checks.py` gets a case for it and one for other `_lei` fields.
- `dictionary/schema.json`: wording for both fields. `scripts/make_dictionary.py` is run unchanged to regenerate `dictionary/data-dictionary.md`.

## When it takes effect
Not before the comment period ends and the written outside comment required by METHOD.md (Appendix C, "Method changes") is received. Until then no record uses `LEI not found`. On adoption the change is logged as a deviation, and the new hashes of `schema.json`, `data-dictionary.md` and `checks.py` are recorded with the release.
