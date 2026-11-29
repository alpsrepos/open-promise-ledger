# P-004: phase 4, other green bonds under the ICMA principles

Scoping note, not a proposal for adoption. Posted 29 November 2026 with P-007. It changes no rule, no file and no record. It reads METHOD.md version 1.0 and P-002.

## 1. What a promise would be

Appendix B (c) of the Method: for another green bond, a promise is "the allocation commitment and any dated allocation or reporting commitment in a framework to which the bond's terms refer". E.10.6 already treats a target the terms define by reference to a framework as a promise, with both sentences quoted. So phase 4 would record:

1. **Allocation commitment.** A framework sentence that gives a share and a time, for example a pledge to allocate in full within a stated number of months. ICMA's allocation guidance shows this form as "invest the proceeds [•] months after issuance" [3]. Without a time, the line takes "Cannot be compared (promise)".
2. **Reporting commitment, per period.** The Green Bond Principles (GBP) say issuers "should make, and keep, readily available up to date information on the use of proceeds", "renewed annually until full allocation" [1]. That is guidance, not a duty: the GBP call themselves "voluntary process guidelines" [1]. So a reporting promise exists only where the framework or terms state it, and its period comes from that text.
3. **Post-issuance review, where promised.** The GBP say "it is recommended" that an external auditor or other third party checks allocation after issue [1]; ICMA expects it "annually or until full allocation" [3]. A promise exists only where the framework commits to one.
4. **Impact report, where promised.** The GBP point issuers to the Harmonised Framework for Impact Reporting [1]. Its June 2026 edition asks for reporting "at least on an annual basis", suggests core indicators such as "Annual GHG emissions reduced/avoided in tonnes of CO2 equivalent/a", and offers templates in Excel [4]. An impact figure is an observation, not a promise, unless the framework states a target number and date.

The GBP ask for a list of projects, "the amounts allocated, and their expected impact", or portfolio figures where detail is limited [1]; ICMA also asks for unallocated balances and the share of refinancing [3]. These are observation fields.

## 2. Public sources and the frame

**Frame source, Euronext.** The phase 1 rule can be reused: every ISIN typed "Green Bond" in the Euronext ESG bonds list on a stated date, minus bonds designated EuGB (those go to phase 2). The file of 26 November 2026 holds 907 Green Bond ISINs first listed from 21 December 2024 to 26 November 2026 alone (P-002, open question 1). Its reuse terms forbid compilations without written permission [6]; E.2 handles that by publishing hashes only.

**"Other exchanges by the same rule".** The rule needs a public, dated, downloadable list with a green type. What was found:
- Wiener Börse runs a Vienna ESG Segment based on the ICMA principles; an external review "must be sent to us upon application" [5]. The page links a bond search, not a file, and its reuse terms were not read.
- LuxSE's LGX lists green securities [7]; its DataHub is a subscription [8].
- The ICMA database runs on LGX DataHub; the LuxSE terms allow use "for its own internal business purposes", exclude "any raw Data" from display and prohibit further distribution [2].
- Climate Bonds Initiative screens bonds into its own dataset; its methodology is given "for internal, non-commercial use", and public use needs written permission [9]. Its bond-level terms were not found.

No list with open reuse terms was found. Under E.2, databases are never sources for a record anyway; they could only help count.

**Seed.** As in P-002: groups by GLEIF parent, sorted, shuffled with a EuroMillions seed drawn after the frame deposit. A stratum per exchange, never pooled.

## 3. Status rule

Allocation commitments take the E.5 order as in P-002 P2.7, column 1: "Stated as reached" or "Stated as not reached" from an issuer or reviewer statement on full allocation; else a comparison of the allocated share at the observation date. Reporting commitments take P-002's column 2, with "Report found" and "Cannot be matched (document)", if phase 2 adopts them. The deadline comes from the framework; where it gives none, the 270-day fallback of Appendix D applies, as for SLBs. A bond whose framework promises no report gets no reporting promise, so rules 8 and 9 never fall on a duty that was not stated.

## 4. Main obstacles

- **Machine reading and volume.** 907 Green Bond ISINs first listed in under two years on one exchange (P-002), frameworks in free text and many languages, with no template (ICMA's allocation guidance has no report template [3]). Two AI readings per instrument and a full editor check do not scale to this. Screening needs a registered AI question per bond and a script.
- **One framework, many bonds.** A framework covers a programme, and reports are often portfolio-wide [1]. A report will often not match one ISIN, so "Cannot be matched (document)" may dominate.
- **Rights.** No reusable list; website terms differ per issuer (E.6, P-001).
- **Legal terms.** The GBP are voluntary [1]. The record must say the issuer wrote the commitment, not that any rule required it. "Green" is the issuer's own label (E.2: the project does not reclassify).

## 5. What must exist first

1. Phase 2 run once, so the two reporting labels and the P2.7 table are tested.
2. A phase 4 screening script and a registered screening question, tuned on a pilot.
3. A decision on the frame: Euronext only, or Euronext plus one more list with readable reuse terms.
4. Written permission from Euronext (the request logged in protocol/deviations.md on 26 November 2026), or acceptance of hash-only publication.
5. A cap on frameworks read per release, set from the hours a pilot takes.

## 6. Open questions

1. Is a framework commitment without a date worth recording, or only dated ones?
2. Should impact figures be observations only, or can a framework impact target be a promise?
3. Which second exchange list, if any, has terms that allow use?
4. Is the current GBP edition still June 2025? The ICMA principles page did not load; the June 2026 news names updated guidance but not a new GBP [10].
5. How should one portfolio report be split across many ISINs?

## Sources

Retrieved 28 November 2026. Secondary sources are not used.

[1] ICMA, Green Bond Principles, June 2025 (section 4, Reporting, and the "Key Recommendations" section): https://www.icmagroup.org/assets/documents/Sustainable-finance/2025-updates/Green-Bond-Principles-GBP-June-2025.pdf
[2] ICMA, Sustainable Bonds Database, with LuxSE terms: https://www.icmagroup.org/sustainable-finance/sustainable-bonds-database/
[3] ICMA, Guidance on Allocation Reporting, June 2025: https://www.icmagroup.org/assets/documents/Sustainable-finance/2025-updates/Guidance-on-Allocation-Reporting-June-2025.pdf ; page: https://www.icmagroup.org/sustainable-finance/impact-reporting/allocation-reporting
[4] ICMA, Handbook Harmonised Framework for Impact Reporting, June 2026: https://www.icmagroup.org/assets/documents/Sustainable-finance/2026-updates/Handbook-Harmonised-Framework-for-Impact-Reporting-June-2026.pdf
[5] Wiener Börse, Vienna ESG Segment: https://www.wienerborse.at/en/listing/debt-securities/vienna-esg-segment/
[6] Euronext, Terms of Use (updated 29 April 2021), as recorded in P-002 [10]: https://www.euronext.com/en/terms-use
[7] Luxembourg Stock Exchange, Sustainable securities on LGX, as recorded in P-002 [11]: https://luxse.com/discover-lgx/sustainable-securities-on-lgx
[8] Luxembourg Stock Exchange, LGX DataHub offering, as recorded in P-002 [12]: https://luxse.com/discover-lgx/additional-lgx-services/lgx-datahub/lgx-datahub-offering
[9] Climate Bonds Initiative, Green Bond Dataset Methodology: https://www.climatebonds.net/data-insights/market-data/green-bond-dataset-methodology
[10] ICMA news, 22 June 2026: https://www.icmagroup.org/News/news-in-brief/the-principles-publish-complementary-guidance-for-climate-transition-bonds-a-comparison-of-their-standards-with-the-eugb-and-a-paper-on-structural-demand-for-sustainable-bonds/

The quotations from [1] were compared with the June 2025 document again on 29 November 2026. The wording taken from [2] to [10] was not compared with the sources again on that date.

Not read: ICMA Green Bond Principles page, https://www.icmagroup.org/sustainable-finance/the-principles-guidelines-and-handbooks/green-bond-principles-gbp/ (request not answered in time).
