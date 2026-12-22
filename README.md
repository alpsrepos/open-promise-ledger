# Open Promise Ledger

An open record of the measurable targets that issuers set in sustainability-linked bonds, and of what the issuers and their external reviewers later published about them.

The Ledger does not rate, score or rank issuers or instruments, and does not propose or suggest any investment decision. It records what issuers stated, with the page and the quote.

**Status: draft, before the first release.** Two student editors, not yet independent. The Method and the frame are registered and the pilot of three issuer groups is done. Release 2027.1 is planned for 18 January 2027. No records are published before then.

Editors: Ismet Alp Ceylan (ORCID [0000-0001-7478-6227](https://orcid.org/0000-0001-7478-6227)), a student at Bocconi University, and Hasan Kadri Ozalp, a student at the University of Hamburg, an editor since 22 December 2026 (proposal [P-012](proposals/P-012-two-editors.md), adopted before the end of its comment period and without an outside comment; see protocol/deviations.md). This is not a publication of either university. Contributors are listed in [CONTRIBUTORS.md](CONTRIBUTORS.md).

## What is here

| Folder or file | Contents |
|---|---|
| `METHOD.md` | The Method, version 1.0, registered 28 November 2026 ([DOI 10.5281/zenodo.24626289](https://doi.org/10.5281/zenodo.24626289)) |
| `proposals/` | Proposed changes to the Method and the data dictionary, with their comment periods |
| `dictionary/` | The data dictionary (`data-dictionary.md`) and the schema the checks use (`schema.json`) |
| `frame/` | How the sampling frame was built from the Euronext ESG bonds list, with counts and file hashes. The frame tables are not published, because Euronext's terms of use do not allow it without written permission |
| `data/` | The five record tables (headers only until Release 2027.1) |
| `coder/` | Instructions and empty entry sheets for the AI blind coder |
| `auditor/` | Instructions and the sheet for the AI auditor |
| `scripts/` | Record checks, random order, quote check, comparison |
| `tests/` | Tests run on every change |
| `protocol/` | Logs: deviations, AI runs, searches, corrections |
| `docs/` | The website at [openpromise.org](https://openpromise.org) |

## Comment on a proposal

Write to editor@openpromise.org or open an issue. Each file in `proposals/` gives its closing date.

## Run the checks

```
pip install pytest pypdf scipy
python -m pytest -q tests
python scripts/checks.py --words
```

## Licences

Data and text by the project: [CC BY 4.0](LICENSE-DATA.md). Code: [MIT](LICENSE). Quotes from issuer documents and the documents themselves stay with their rights holders and are not covered by these licences.

## Corrections

Open an issue, or write to editor@openpromise.org. Corrections are accepted with a public source.
