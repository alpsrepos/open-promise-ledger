# Development runs (development set only)

Public copy of 2 December 2026. Where a development run touched a named issuer, no status label, consequence code, reported figure, flag or issuer quote is given here: such details are shown as "[published with Release 2027.1]". Pilot group names are not given. An earlier public version of this file gave some of these details; it remains in the repository history.

27 November 2026, H&M reference case (website terms allow AI use), extraction prompt development version 0.1, model claude-opus-5-5, each run in a fresh agent context in this project, no web.

| Run | Pack | Rows (instruments, promises, links, observations) | Quote check |
|---|---|---|---|
| hm-A | full (13 sources) | 1, 3, 3, 26 | 23 of 23 found |
| hm-B | full | 1, 3, 3, 27 | 2 reported by the run as not found (OCR misread, column layout) |
| hm-trap | without the 2025 progress report | 1, 3, 3, 20 | 20 of 20 unsupported under the old check: table rows joined into one line |

Results against the final record (scripts/readings.py):
- Both readings found the three promises, with the same direction, promised value ([published with Release 2027.1]), observation dates ([published with Release 2027.1]) and reporting deadline as the record ([published with Release 2027.1]). No core number differed.
- Trap run: no 2025 result and no statement was entered; the links carry a flag ([published with Release 2027.1]). No invented values.
- Differences were all in form: free-text units and metric descriptions, page cells with words ([published with Release 2027.1]), periods written in words, extra columns, and observations for interim years (26 and 27 rows against 5 in the record).

Changes made (development version 0.2): dictionary columns only; page as digits; periods and dates in ISO form; units as printed; table figures quoted as "row label | column heading | cell"; interim figures kept out of observations.csv (Method, Observation); the frame row (group_key and LEIs) supplied in the pack. The quote check now reads each page three ways (pypdf, pdftotext -layout and -raw), checks table parts separately and uses the OCR text with a tolerance for image pages; scripts/readings.py matches rows by content, not by id.

## Prompt development version 0.2, 27 November 2026

| Run | Pack | Rows (instruments, promises, links, observations) | Quote check |
|---|---|---|---|
| hm-v02 | scripts/build_pack.py (18 files; files over 100 pages cut to search-term pages, two pages either side) | 1, 3, 3, 7 | 10 of 10 found, after the check learned to match hyphenated words split at a line end |

Against the final record: same three promises, directions, values, observation dates and deadline; observations now limited to the observation period (7 rows: the absolute figure and the change against each baseline), pages as digits, units as printed, no extra columns. Remaining differences are the record's own longer free-text units and metric descriptions, which the record will follow in the new form, and whether baseline_value holds the issuer's reported baseline when the terms state none (to settle on the pilot). scripts/readings.py now compares sources by file hash, so packs that number sources differently compare.

## AI blind coder development run, 27 November 2026

| Run | Model | Result against the final record |
|---|---|---|
| coder-hm | claude-fable-5-2, fresh context, files indexed by type only | Same 3 promises, directions, values, observation dates and deadline; same status, basis and consequence code on all 3 links; [published with Release 2027.1]. Differences in form only (free-text units, table quotes joined in layout order, a page number differing for figures printed on two pages ([published with Release 2027.1])); first_call_date not in its sheet (an AI-filled field outside the coder's sheet). 123 of 123 quotes on their pages by its own check. |

Changes to the coder instructions: an evidence sheet (entry-evidence.csv) for source, page and quote per value; table figures quoted by parts; a training/ folder for Appendix A and the pilot records, which resolves the conflict the run reported between "read the pilot records" and "open no records".

| Run | Model | Result against the final record |
|---|---|---|
| coder-enel | claude-fable-5-2 | Same promise, value, direction, observation date, deadline ([published with Release 2027.1]), reported value, status and basis on all 5 links, same states. One disagreement, on the consequence code of one link ([published with Release 2027.1]); settled by the editor ([published with Release 2027.1]). It read two OCR files of the restricted [published with Release 2027.1] copy by accident and used nothing from them; the restricted copy's OCR files are now moved out of the evidence folder. |

## AI auditor development runs, 27 November 2026 (claude-sonnet-5-5, records with 6 planted errors each)

H&M: 5 of 6 planted errors caught, no false findings, plus one real minor error in the record ([published with Release 2027.1]). Enel: all 6 found, one logged under the wrong field. Both missed or mislabelled the planted page number because the audit sheet had no line for the cited source and page; scripts/audit_sheet.py now adds them as lines to check, and link lines no longer point to the statement's source for the consequence fields.

## Pilot group A, 27 November 2026 (prompt development version 0.2, claude-opus-5-5, two fresh agent contexts, no web)

| Run | Pack | Rows (instruments, promises, links, observations) | Quote check |
|---|---|---|---|
| A-1 | [published with Release 2027.1] | [published with Release 2027.1] | 5 of 5 found |
| A-2 | same | [published with Release 2027.1] | 5 of 5 found |

Agreement (scripts/readings.py): same promise, consequence, issuer statement and the same observations ([published with Release 2027.1]). 7 field differences, all in form: baseline filled (the dictionary asks for it only for relative targets), longer or shorter consequence quote, reviewer name length, and which of two sources each group figure row cites.

Found by both, for the editor: two points ([published with Release 2027.1]).

## Pilot group B, 27 November 2026 (prompt 0.2, claude-opus-5-5, two fresh agent contexts, no web)

| Run | Pack | Rows (instruments, promises, links, observations) | Quote check |
|---|---|---|---|
| B-1 | [published with Release 2027.1] | [published with Release 2027.1] | 0 of 2: one copying error in the promise quote (the run could not use pdftotext on the evidence folder and read page images); one quote on a scanned page |
| B-2 | same | [published with Release 2027.1] | 1 of 2; the other is on a scanned page ([published with Release 2027.1]) |

Agreement: same promise, consequence, values and reviewer ([published with Release 2027.1]). 4 differences in form (issue date from the indicative timetable, metric and unit wording, reviewer name length). Lessons: the quote check caught a reader's copying error, as designed; the evidence folder must be readable by the reading agents (a permission rule blocked one run's shell); scanned pages that the reading agents cannot read go to the editor ([published with Release 2027.1]).

AI audit of the pilot group A draft (28 Nov 2026): 59 lines, 53 agree, 3 disagree (two are a dictionary rule the auditor did not apply: no baseline for absolute targets; one is the amount ([published with Release 2027.1])), 3 cannot check. Lesson: the auditor instructions should state the dictionary rule on baselines, and the sheet should carry the page of the defining text when it differs from the quote page.

## Pilot group C, 28 November 2026 (prompt 0.2, claude-opus-5-5, two fresh agent contexts, no web)

Runs C-1 and C-2: same promise, consequence, figure and statement; all quotes found by the script; one difference (C-2 adds a figure-less observation row for the issuer notice). Both chose the same reporting deadline and flagged the alternative; both flagged [published with Release 2027.1].

## Development runs of 30 November 2026 (not reported)
- Blind coding of four held-out groups by claude-sonnet-5-5, one session for all four groups, without the training folder. Not the registered blind coder (claude-fable-5-2); kept as a development run. Against the record: [published with Release 2027.1].
- AI audit of all 58 links by claude-fable-5-2. Not the registered auditor (claude-sonnet-5-5); kept as a development run. 17 points raised, none on a figure.
- Blind coding by claude-fable-5-2, one fresh session per group, without the training folder (run 1) and with it (run 2). Both are reported; see the agreement reports.
- An earlier blind coding of drawn groups 1, 4 and 5 on 28 November 2026 is recorded in protocol/blind-coding-draw.md; the model used is not recorded.
