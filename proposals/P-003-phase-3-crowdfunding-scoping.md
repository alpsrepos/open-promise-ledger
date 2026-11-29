# P-003: phase 3, crowdfunding offers under Regulation (EU) 2020/1503

Scoping note, not a proposal for adoption. Posted 29 November 2026 with P-007. It changes no rule, no file and no record. It reads METHOD.md version 1.0 and P-002.

## 1. What a promise would be

Appendix B (d) of the Method already says it: for an offer under Regulation (EU) 2020/1503, a promise is "each item filed in the Open Promise format". So one promise would be one filed line. A line with a number and a date can be compared; an invented example: "200 kWp installed by 30 June 2028, reported by 30 September 2028".

The law gives a second, smaller anchor. Each offer has a key investment information sheet (KIIS), drawn up by the project owner [1]. Its Part A asks for "a description of the crowdfunding project, including its purpose and main features and the intended use of the funds raised" [2]. A KIIS line with an amount or a share and a date could be a promise of the same kind as a phase 5 line (P-005). A KIIS without a number or date gives "Cannot be compared (promise)".

The units of E.4 fit: the instrument is the offer, held by its KIIS identifier; the promise is the filed line; the link holds any payment change in the offer terms; the observation is what the project owner later publishes.

## 2. Public sources and the frame

- **The KIIS.** The platform must give it to prospective investors, one per offer [1]. It must not exceed six A4 sides when printed [1]. It follows the model in the Annex to Delegated Regulation (EU) 2022/2119 [2]. It must be made available "as soon as the relevant crowdfunding offer is published" [2]. Nothing found says it must be public to anyone who is not a prospective investor, and many platforms show offers only after sign-up (to check in the pilot).
- **The offer identifier.** Each KIIS carries "a standardised, permanent and unique identifier": the platform's LEI plus an eight-digit code unique to the offer, unchanged by translation or update [2]. This is the one machine-readable hook: it gives a stable instrument key.
- **No ex ante approval.** KIISs "shall not be subject to ex ante approval by the competent authorities"; an authority may ask for notice seven working days before one is made available [1]. So no authority publishes a KIIS list.
- **ESMA register.** ESMA keeps a public register of crowdfunding service providers [1]. It sits inside ESMA's register of MiFID, UCITS, AIFMD, EuSEF, EuVECA and ECSPR entities, and results export as PDF or CSV [3]. It lists platforms, not offers. ESMA counted 229 authorised providers at end-2024, 181 of which had raised funds, and EUR 4.25 bn raised in 2024 [4].
- **Offer data.** Platforms report funded projects to their authority each year, confidentially; ESMA publishes only aggregated statistics [1] [4]. ESMA's 2025 report gives no figure for green projects [4].

**Frame with a published seed.** Two options, both rule-based:
1. Filing frame: every offer filed in the Open Promise format by a public form up to a stated date. This is a census, not a sample, and needs no seed. It describes filers only.
2. Platform frame: the ESMA register CSV downloaded on a stated date, filtered to authorised crowdfunding providers, hashed, sorted by LEI and put in random order with a seed drawn as in frame/REGISTRATION.md. The editor then reads the public offer pages of each platform in that order. This gives a sample of platforms, not of offers, and every platform that shows no offer without sign-up takes a disposition such as "offers not public".

## 3. Status rule

The E.5 order applies unchanged for filed lines with a number and a date: rules 1, 2, 3, 4, 5, 6 and 7 as written, with the filed reporting date as the deadline in place of the 270-day fallback. Rules 8 and 9 change. Appendix B (d) of the Method already says "No report found by the editor" is not used where the borrower has no duty to report; the line reads "no public report; none required". This would be a new label, held in a phase 3 schema only, as P-002 did for its two labels. The texts read here set no duty on the project owner to publish anything after the offer closes; that is the editor's reading and is to check before any protocol.

## 4. Main obstacles

- **Rights and privacy.** KIISs may sit behind a platform login, so reading them may need the platform's terms to allow it. The E.6 terms check runs per platform. Project owners can be natural persons.
- **Machine reading.** No KIIS format is machine-readable beyond the identifier; Delegated Regulation (EU) 2022/2119 sets a model, not a data format [2]. The open format would be the only machine-readable source, and it does not exist yet.
- **Volume.** The market is large (over 10,000 loan-based projects in 2024 [4]), and many offers may have no number and date (to check in a pilot).
- **Legal terms.** "Promise" must not read as a legal duty. A KIIS carries civil liability for the project owner [1]; the record must not look like a finding on that.

## 5. What must exist first

1. A public filing form and a phase 3 schema (instrument key = KIIS identifier).
2. At least one platform or project owner willing to file.
3. A wording for the new label, adopted by the Appendix C procedure.

## 6. Open questions

1. Filing frame or platform frame? The first is easy but self-selected; the second is a sample but mostly of offers with no checkable line.
2. Are KIIS lines promises on their own, or only filed lines?
3. If a project owner files in the format, does the filing itself create a duty to report, so that "No report found by the editor" can apply?
4. Do platform terms of use allow reading offer pages after login? If not, phase 3 is filing-only.
5. Is the ESMA CSV export reusable under ESMA's terms (not read here)?

## Sources

Retrieved 28 November 2026. Secondary sources are not used.

[1] Regulation (EU) 2020/1503, Articles 14, 16 and 23, read on EUR-Lex: https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32020R1503 ; Article 23 wording also read at https://www.legislation.gov.uk/eur/2020/1503/chapter/IV (EU text as copied there).
[2] Commission Delegated Regulation (EU) 2022/2119 of 13 July 2022 (KIIS technical standards), Articles 1 to 3, Recital 2 and the Annex model: https://eur-lex.europa.eu/eli/reg_del/2022/2119/oj/eng
[3] ESMA Registers, Publication Interface Help File: https://registers.esma.europa.eu/publication/helpPage
[4] ESMA, "Crowdfunding in the EU 2025", 22 December 2025, reference year 2024: https://www.esma.europa.eu/sites/default/files/2025-12/ESMA50-481369926-30854_ESMA_Market_Report_Crowdfunding_in_the_EU_2025.pdf

The figures from [4] were compared with that report again on 29 November 2026. The wording taken from [1], [2] and [3] was not compared with the sources again on that date.

Not read: Implementing Regulation (EU) 2022/2120 (reporting formats), https://eur-lex.europa.eu/eli/reg_impl/2022/2120/oj/eng (fetch refused by the site); ESMA's databases page, https://www.esma.europa.eu/databases-and-registers (site error).
