# P-005: phase 5, use-of-proceeds lines in EU IPO prospectuses

Scoping note, not a proposal for adoption. Posted 29 November 2026 with P-007. It changes no rule, no file and no record. It reads METHOD.md version 1.0 and P-002.

## 1. What a promise would be

Appendix B (e) of the Method: for an initial public offering, a promise is "each line of the use-of-proceeds section that states an amount or share and a period".

The law fixes where that section is. The securities note for equity securities (Annex 11 to Delegated Regulation (EU) 2019/980) asks, at item 3.4, for "Reasons for the offer and, where applicable, the estimated net amount of the proceeds broken into each principal intended use and presented in order of priority of such uses" [2]. If the proceeds will not cover all uses, the issuer states "the amount and sources of other funds needed", and gives details where proceeds are used to buy assets, fund announced acquisitions, or "discharge, reduce or retire indebtedness" [2]. The summary repeats it under "Why is this prospectus being produced?", including "the use and estimated net amount of the proceeds" (Article 7(8)) [1]. The new EU Follow-on and EU Growth issuance annexes keep the same words (Annex 30 item 11.1, Annex 34 item 13.1) and add no ESG item for equity [4].

So one promise is one row of item 3.4 with an amount or share and a period, for example "about EUR 120 m for two new plants, over 2027 and 2028". The text says "estimated"; every line keeps the word, as P-002 does for the factsheet.

## 2. Public sources and the frame

- **Publication.** Once approved, the prospectus "shall be made available to the public by the issuer", in electronic form on a website [1]. It "shall be downloadable, printable and in searchable electronic format that cannot be modified" [1]. The home authority publishes all approved prospectuses on its website [1]. ESMA publishes all prospectuses it receives "through a storage mechanism" with free access and search [1]. They stay public for at least 10 years [1]. (This is the 2017 text read on EUR-Lex; the Listing Act amendments were not read.)
- **ESMA register.** The ESMA prospectus register holds documents approved by EEA authorities: registration documents, securities notes, summaries, supplements and final terms. It is searchable by issuer, LEI, ISIN, Member State and security type, and the documents can be downloaded [5]. Results of ESMA registers export as PDF or CSV [3].
- **Metadata.** A Commission act of 23 February 2026, C(2026) 1021, updates the data used to classify prospectuses and requires authorities to send it "in a common XML format", applying from 10 July 2026 [6]. That classifies documents; it does not carry the use-of-proceeds rows, which stay in the PDF.
- **Later figures.** No EU rule was found in the texts read that requires a later report on use of proceeds. Observations would come from annual reports and regulated announcements, as in phase 1.

**Frame with a published seed.** Download the ESMA register list of equity prospectuses approved in a stated window, filtered by security type, on a stated date; record the export hash; keep documents tied to an admission to trading (the IPO itself is read from the document). Group by GLEIF parent, shuffle with a EuroMillions seed as in frame/REGISTRATION.md, screen in order.

## 3. Status rule

The E.5 order applies as written, with the editor's comparison under rule 5 kept narrow:
- Rule 2, **Cannot be compared (promise)**: a row with no amount or share, or no period. Expected for many rows, since item 3.4 asks for amounts only "where applicable" and asks for no period [2].
- Rule 3, **Not yet due**: the end of the stated period is after the status date.
- Rule 4, **Stated as reached** / **Stated as not reached**: the issuer states that the proceeds were or were not used as set out.
- Rule 5: only where the issuer reports the amount spent on the same use for the same period. A capital expenditure total for the whole group does not match one use: rule 6, **Cannot be compared (figure)**.
- Rules 7 to 9: no reporting duty exists, so the phase 3 label "no public report; none required" (P-003) would replace rules 8 and 9.

## 4. Main obstacles

- **Hard to check.** Item 3.4 asks for uses and amounts, not for a period or a later report [2]. Spend may be reported for the whole company, not per stated use (to confirm in a pilot). So most lines may end in rule 2 or rule 6.
- **Scope.** Section 1 of the Method records "a sustainability target". An IPO use such as "general corporate purposes" or debt repayment is not one. Phase 5 needs a rule for which IPOs and which rows are in scope, for example rows the issuer itself labels green, which would need a list the law does not give for equity [4].
- **Legal terms.** A label that reads as "did not do what the prospectus said" could be read as a claim of misstatement. The fixed texts would need legal reading.
- **Machine reading.** Prospectuses are long; the pack rule of E.6 needs new search terms ("use of proceeds", "net proceeds", "reasons for the offer"), in many languages.
- **Rights.** ESMA's register terms of reuse were not read. Issuer site terms still need the E.6 check; a regulator copy can serve where an issuer site blocks access (P-001, effect).

## 5. What must exist first

1. A scope rule for which rows are sustainability promises.
2. A legal reading of the labels for equity issuers.
3. The ESMA register terms read and recorded; a test export hashed.
4. Phase 3's "none required" label adopted, or its own.
5. A pilot of a few IPOs to count rows with both an amount and a period before any frame is fixed.

## 6. Open questions

1. All IPO use-of-proceeds rows, or only those the issuer presents as environmental?
2. Should follow-on and EU Growth issuance prospectuses count, given they share the item [4]?
3. Is "estimated" in item 3.4 enough to make every row a target, or only rows with a period?
4. Does the Listing Act text change Article 21 or the ESMA mechanism (for example the link to the European Single Access Point) [6]?
5. Is the Commission act C(2026) 1021 published in the Official Journal, and under which number?

## Sources

Retrieved 28 November 2026. Secondary sources are not used.

[1] Regulation (EU) 2017/1129 (Prospectus Regulation), Articles 6(1), 7(8) and 21, original text read on EUR-Lex: https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32017R1129
[2] Commission Delegated Regulation (EU) 2019/980, Annex 11, item 3.4, adopted text: https://www.legislation.gov.uk/eur/2019/980/pdfs/eur_20190980_adopted_en.pdf
[3] ESMA Registers, Publication Interface Help File: https://registers.esma.europa.eu/publication/helpPage
[4] Annexes to the Commission Delegated Regulation amending Delegated Regulation (EU) 2019/980 (EU Follow-on and EU Growth issuance prospectuses), C(2026) 1372 final, 4 March 2026, Council document 7264/26 ADD 1: https://data.consilium.europa.eu/doc/document/ST-7264-2026-ADD-1/en/pdf
[5] Financial Supervision Commission (Bulgaria), "Prospectuses and supplements of EU issuers" (describes and links the ESMA register: https://registers.esma.europa.eu/publication/searchRegister?core=esma_registers_priii_documents): https://www.fsc.bg/en/about-fsc/international-cooperation/prospectuses-and-supplements-of-eu-issuers/
[6] Commission Delegated Regulation amending Delegated Regulation (EU) 2019/979 (classification data), C(2026) 1021 final, 23 February 2026, Council document 6801/26: https://data.consilium.europa.eu/doc/document/ST-6801-2026-INIT/en/pdf

The wording taken from [1] to [6] was not compared with the sources again on 29 November 2026.

Not read: ESMA's databases page, https://www.esma.europa.eu/databases-and-registers (site error); https://eur-lex.europa.eu/eli/reg_del/2026/395/oj/eng (robots file not reachable); the consolidated text of Regulation (EU) 2017/1129.
