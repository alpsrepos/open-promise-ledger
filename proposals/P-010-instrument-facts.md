# Proposal P-010: optional facts about an instrument, as printed in its own documents

Status: public proposal, posted 2 December 2026. Comment period: 14 days, comments until 16 December 2026. Comments: editor@openpromise.org or an issue on the GitHub repository.

## Why

1. A reader who looks at a bond in the ledger sees the promise, the source page and the status. The reader cannot see who arranged the bond, who gave the second-party opinion, where the bond is listed, which law governs it or who acts for the holders, although each of these is printed in the same final terms, prospectus or bond terms that the editor already reads for the promise. These facts are useful next to the promise, and each is checkable at a page.
2. The facts are not equally easy to read. A trial reading of the saved documents of 31 bonds found a value for each field in 21 to 31 of the 31 bonds. It also found limits that the rules below have to meet:
   - Some documents name no second-party opinion provider (4 of 31). For the external reviewer, 8 of 31 only define the role without naming anyone, 1 names a firm only for another figure, and for 1 bond no terms are saved.
   - For one bond only two issuer announcements are saved and no terms document, so the saved documents of that bond print no governing law and no trustee or agent. Silence in the saved documents is not silence in the terms, so the field is recorded as `not printed` in the documents read, with those documents listed in the note (G7).
   - In all 32 listing statements (a bond can have more than one) the document describes an application, an expected application or an obligation to list. None states that the bond was admitted.
   - Final terms of a programme often leave the law, the status and the agent to the base prospectus, and list the dealers of the programme in one place and the managers of the tranche in another.
   - Of the 21 bonds with a named external reviewer, 11 have the name only in a later document (an issuer report, a letter of the reviewer or a notice), not in the bond's own document.
3. Without a rule, each reader will fill these gaps differently, and a field with no rule for "not printed" invites a guess. The Method needs the definition, the allowed sources, the locator and the rule for silence for each fact before any is shown.

## Proposed change

The change adds an optional table of facts about an instrument. A fact is entered only when an admitted document prints it, and only in the words printed. Where it is not printed, the stored value is `not printed` (see "When a document is silent") and nothing is filled from elsewhere.

### General rules

**G1. Table shape.** A new table `instrument_facts` in the data dictionary, one row per value, key `fact_id`. A fact with several values (several banks, two venues, two agents) has several rows. Fields:

| Field | Meaning |
|---|---|
| `fact_id` | Project identifier. |
| `instrument_id` | The instrument the fact belongs to. |
| `fact_type` | One of: `manager`, `second_party_opinion_provider`, `external_reviewer`, `listing_venue`, `governing_law`, `coupon_at_issue`, `notes_status`, `trustee_or_fiscal_agent`. |
| `value` | The words as printed, in the language of the document, or `not printed` (G7). |
| `role_label` | For names: the label as printed ("Joint Lead Managers", "Representative of the Masse"). For a later reviewer row without a label: the role words as printed ("limited assurance"). Otherwise empty. |
| `position` | "i of n" in a list as printed; otherwise empty. |
| `party_lei` | Optional. Only for names of parties (banks, reviewers, agents); see G5. The field name ends in `_lei`, so the LEI check of the checks script applies to it. |
| `source_id` | A row of `sources`. |
| `source_kind` | One of: bond document; framework or opinion; regulated announcement; issuer notice; later report or notice (G2). |
| `source_date` | The date printed on the document as YYYY-MM-DD, or the year if no date is printed. |
| `named_at` | Only for `second_party_opinion_provider` and `external_reviewer` rows that carry a name: "at issue" or "later" (G3). |
| `page` | The page where the words are printed (or, for a source without pages, the heading), as for other values (E.2). Empty where the value is `not printed`. |
| `quote` | The words that state the fact (G4). Empty where the value is `not printed`. |
| `note` | The reader's remarks only: for example the legal name of a bank printed elsewhere, or which documents were read (always, where the value is `not printed`). Never a value. |

A bank that is printed under two role labels has two rows. A list printed on a cover and again in a later section is two lists with their own rows and pages. The order in a two-column layout is left to right, top to bottom. Short names are kept as printed; a legal name printed elsewhere in the document goes in the note.

**G2. Source kinds.** "Bond document": the final terms, the prospectus, offering circular or securities note of the issue, the base prospectus that the final terms refer to (by date, with the supplements named there), the bond terms, or the programme document. "Framework or opinion": the issuer's framework or the second-party opinion itself, as published by the issuer or the provider. "Regulated announcement": a regulated announcement of the issuer (E.2). "Issuer notice": a notice of the issuer to the market, such as a pricing notice. "Later report or notice": an issuer or reviewer report, a letter of the reviewer or a notice dated after the issue date. Not admitted for these facts: investor presentations, press releases that are not regulated announcements, marketing material, news, data vendors, ratings and third-party summaries (E.2). Which kinds each field accepts is stated under the field. Where several kinds print a fact, the first kind in the order of the list above that prints it is the source, subject to G3; if two kinds name different parties, both rows are entered, except where an item says that later documents are not used or are used only when no earlier row exists.

**G3. Named at issue and named later.** For a second-party opinion provider or an external reviewer, `named_at` is "at issue" when the source is a bond document, or when it is any other admitted document dated on or before the issue date. It is "later" when the source is not a bond document and is dated after the issue date. A "later" row is entered as its own row, is shown with the word "later", and is never merged with an "at issue" row. The Method does not infer that a party named later is the party of the role defined in the terms.

**G4. Quotes.** E.2 limits quotes to "the sentence or table row that states the target or the figure". For these facts the same limit applies to the sentence, list line or table row that states the fact, and to nothing more. A list of names is quoted by list line. A sentence longer than 25 words is quoted cut to fewer than 25 words, with "..." for the words left out. Every word of a value is printed on the cited page, in the order of the page; words left out are marked "...". Where a clause makes part of the terms subject to another law, the sentence that does so is its own row and its own quote (item 5).

**G5. LEI.** An LEI is recorded only where the name is matched to one entity by a GLEIF search by name and country (the country of registration printed in the document, or the group name for a local member firm), logged with date, search terms and number of hits, and a saved copy of the result page with its SHA-256 hash, as P-006 proposes. P-006 allows the value "LEI not found" only in `publisher_lei` (and in P-002's `external_reviewer_lei` if adopted) and expressly not in its other named fields (`issuer_lei`, `guarantor_lei`, `reporting_entity_lei`). This proposal therefore asks for one extension: that the same value, after the same search, may be used in `instrument_facts.party_lei`. Until P-006 is in force and its text is extended in this way, `party_lei` is left empty where no match is found. No LEI is invented.

**G6. Relation to the existing sources fields and the Method rules on sources.**
- `sources` has one `publisher_lei` and no publisher name; the name is in the title. A saved opinion file therefore carries the provider's LEI (where one exists), not the provider's name. The new table does not use `publisher_lei`; it points to a source row with `source_id`.
- E.10.10 and the text of `publisher_lei` limit sources to documents of the issuer, a guarantor, the reporting entity or a named external reviewer. A second-party opinion provider that a bond document names is treated, for this table only, as a named external reviewer, so that its saved opinion may be a source for the provider's own name. The opinion is never used for a target or a figure (E.4). This is a widening of E.10.10, stated here.
- The table `observations` already has `external_reviewer` (the provider name for one reported figure) and `external_review_as_described` (the reviewer's own words). They stay as they are. The new `external_reviewer` rows record the party that a document names for the instrument. They do not read from, change or reconcile the observation fields. If the two differ, both are shown.
- E.2 ("Identifiers") takes the instrument's listings from the registered Euronext file, which records bonds listed on the download date. The listing venue here is a different fact: the venue and the words that the bond's own document uses for it. Neither replaces the other, the new field is not used for frame membership, and where they differ no one is corrected.

**G7. When a document is silent.** One stored value, `not printed`, with no page and no quote on the row. The note lists the documents read.
- `not printed`: the documents that this field accepts were read and the fact is not in them. The AI's output "not found in the supplied documents" (E.6) is stored as `not printed`. A generic definition of a role without a name is also `not printed`, and the label as printed goes in `role_label`.
- Where the terms, final terms or prospectus that would carry the fact are not among the saved documents of the bond, the rule is the same: the field is recorded as `not printed` in the documents read, the note lists those documents and says that no terms document is saved. There is no second code, and this holds for every field, managers included, except that item 1 allows a regulated announcement of the issue as the source of managers.
`not printed` does not say that the terms are silent. It says that the documents listed in the note do not print the fact. In particular, a base prospectus that lists dealers of the programme does not make them managers of the tranche: if the tranche document prints no managers, the value is `not printed` and the note says that programme dealers are listed elsewhere.

**G8. How the facts are checked.** As for the other descriptive fields (E.6, "Other uses of AI"), and as the Method describes the AI readings: the AI is the first reader, "not an independent coder" (E.6), and it reads the documents twice, each time in a new chat. The two readings use the same model and "are not independent" (E.7); their agreement is reported only as run-to-run stability, without a pass mark (E.7, "Other measures"). A script checks that each quote is on its cited page, and a script, never the AI, compares the two readings. The editor checks every fact at the page, whether or not the two readings agree, after which the field is marked "AI-filled, human-checked". These facts are kept out of all agreement and validation figures (E.6, E.7) and are not core fields for the audit's error rule. A fact on which the two readings differ, or which the editor does not confirm at the page, is not shown.

### The eight fact types

**1. Managers or bookrunners** (`manager`).
- Value: the name of each bank that the document lists for this issue, as printed. `role_label`: the heading as printed ("Joint Lead Managers", "Joint Bookrunners", "Global Coordinators", "Co-Managers", "Active", "Passive", "Sustainability-Linked Structuring Agents", "Sole Sustainability Structuring Advisor"). Structuring agents and advisors belong in this field with their own label. The label is kept because labels differ by market and document and do not mean the same thing everywhere.
- Allowed source kinds: bond document. Where no bond document of the issue is saved, a regulated announcement of the issue (E.2, "terms cannot be obtained") with the value as printed there.
- Locator: the page of the list. For final terms: the item on managers or dealers of the tranche. For a prospectus or offering circular of a stand-alone issue: the cover and the section on subscription and sale, each as its own list.
- Tranche or programme: the tranche's list is the value. The base prospectus's list of programme dealers is not entered.
- Silent: `not printed` (G7). A label such as "Sole Global Coordinator" without a bank name is `not printed`, with the label in `role_label`. Where no terms document of the bond is saved, the same value, with the documents read in the note.
- Later documents: not used.

**2. Second-party opinion provider** (`second_party_opinion_provider`).
- Value: the provider as printed in the source.
- Allowed source kinds, in the order of G2: bond document (including the base prospectus and its supplements that the final terms refer to); framework or opinion dated on or before the issue date: the source where no bond document names the provider, and a second row where a bond document names a different provider (Mismatch); regulated announcement of the issue, where no bond document is saved; later report or notice, as a "later" row. Not admitted: investor presentations, press releases that are not regulated announcements.
- Locator: the page. A bond document usually names the provider in the section on the use of proceeds or on the framework. The front page of a saved opinion is the locator for a name taken from the opinion.
- Silent: `not printed`. The field is not completed from a web page. A document that speaks of an unnamed "SPO Provider" is `not printed`.
- Later documents: allowed as a "later" row only when no earlier row exists.
- Mismatch: where the bond document names one provider and a saved opinion shows another, both rows are entered.

**3. External reviewer** (`external_reviewer`).
- Value: the name of the party that a document names as reviewer of the promise's reporting, as printed. `role_label`: the label as printed ("External Verifier", "External Reviewer", "Assurance Provider", "Verification Agent"), or for a later row the words of the review as printed ("limited assurance").
- Allowed source kinds: bond document ("at issue"); later report or notice, namely the issuer's report on the target, the reviewer's own statement or a letter of the reviewer ("later").
- A party is entered only where the document gives it a role in the review of the target or of the section that reports it, by a role label or by words of review applied to that target or section. A party named only for another figure (for example a baseline) or only as statutory auditor, without such words, is not entered; the sentence may be in the note. A reviewer that is also the issuer's statutory auditor is entered under the role it is named for, and the note says that it is also named as auditor, without comment on what that means.
- Locator: the page where the name stands (for a letterhead or signature, the page of the letterhead or signature).
- Silent: `not printed` (G7) where a document only defines the role ("any qualified provider appointed by the issuer"), with the label in `role_label`, and where no terms document is saved, with the documents read in the note.
- Later documents: allowed, as their own rows, G3.

**4. Listing venue** (`listing_venue`).
- Value: the name of the venue as printed ("Euronext Dublin", "the regulated market of Euronext Paris"). The words that tie the bond to it are the quote ("Application has been made", "will be made", "shall use reasonable endeavours to ensure that the Bonds are listed"). The value never contains those words and no row says "listed" unless the document does.
- Allowed source kinds: bond document (cover, the section on admission to trading, the final terms item, or the bond terms clause). A later notice of the venue or the issuer that states that the bond was admitted, saved with its page, is its own row.
- Rule: an application, an expected application and an obligation to list are entered as such in the quote and are not shown as listed. A market that the document itself says is not a regulated market is entered with that statement as a second row. A bond with two venues has two rows.
- Silent: `not printed`.
- Later documents: only for an admission, as above.

**5. Governing law** (`governing_law`).
- Value: the law as printed ("English law", "laws of France", "laws of the Relevant Jurisdiction").
- Allowed source kinds: bond document: the terms and conditions of the notes (in final terms, by reference to the base prospectus that the final terms name), the bond terms, the offering circular, or the statement on the cover of a stand-alone prospectus.
- Locator: the page of the clause on governing law. Second rows: (a) where the clause names a defined term, the page of the definition, with the definition as the quote; (b) where the clause or the same page makes part of the terms (for example the rules on holders' meetings) subject to another law, the sentence that does so is its own row and its own quote, not a summary in the note. An exception printed in the same sentence as the law ("except that Norwegian law will apply to registration") stays in the value.
- Silent: `not printed` (G7), also where no terms document is saved.
- Later documents: not used.

**6. Coupon as printed at issue** (`coupon_at_issue`).
- Value: the initial rate of interest as printed ("0.625 per cent. per annum"), with no words added by the reader (not "fixed" or "annual" unless printed). A floating coupon has two rows: the formula as printed, and the margin as printed. If the document prints a first-period rate in per cent, the rate and its period are entered; if it does not, no figure is worked out from a reference rate on another source.
- Allowed source kinds: bond document (final terms, prospectus, or the programme where the final terms are silent); issuer notice dated on or before the issue date, only where the bond document prints a minimum or a range and not the rate (the source kind is shown as "issuer notice").
- Rule: any change of rate that depends on a promise (a step-up, a premium) stays in the promise record and is not entered here.
- Silent: `not printed`.
- Later documents: not used.

**7. Status of the notes as printed** (`notes_status`).
- Value: the words of the status clause, final terms item or cover wording as printed, with "..." for words left out. No translation into a ranking category, and no word such as "senior" that the page does not use.
- Allowed source kinds: bond document: the Status condition, the final terms item "Status of the Notes", the bond terms, or the cover or title page.
- Locator: the page. Each page is its own row with its own quote: the cover wording and the wording of the conditions are two rows, and a value is never put together from two pages.
- Silent: `not printed` (G7), also where no terms document is saved.
- Later documents: not used.

**8. Trustee or fiscal agent** (`trustee_or_fiscal_agent`).
- Value: the name of each party that the document names for the holders or for payment, as printed. `role_label`: as printed ("Trustee", "Bond Trustee", "Principal Paying Agent", "Fiscal Agent", "Representative of the Masse", "Bondholders' Representative", "VPS Paying Agent"). Labels are not merged: a Masse representative under French law, a trustee under English law and a representative under Greek law are not the same office, and the label shows which.
- Allowed source kinds: bond document: the conditions, the bond terms, the prospectus (general information or the section on agents), the final terms, or the base prospectus that the final terms refer to where the final terms are silent. A party printed under two labels has two rows.
- Locator: the page.
- Silent: `not printed` (G7), also where no terms document is saved. A later notice that names a centralizing or replacement agent is not entered, because it is not stated to be the party named at issue; the note may record it.
- Later documents: not used.

### Worked example

The names below are invented and stand for no real bond, bank or provider. The bond is "Example Issuer AG, 3.000 per cent. notes due 2031, XX0000000000", issued on 15 March 2027, with final terms dated 10 March 2027 and a base prospectus dated 1 February 2027.

| fact_type | role_label | position | value | source_kind | source_date | named_at | page | quote |
|---|---|---|---|---|---|---|---|---|
| manager | "Joint Lead Managers" | 1 of 2 | Alpha Test Bank | bond document | 2027-03-10 | | 8 | "Joint Lead Managers: Alpha Test Bank, Beta Sample Bank" |
| manager | "Joint Lead Managers" | 2 of 2 | Beta Sample Bank | bond document | 2027-03-10 | | 8 | same line |
| second_party_opinion_provider | | | Example Rating Co | bond document | 2027-02-01 | at issue | 31 | "reviewed by Example Rating Co which provided a second-party opinion" |
| external_reviewer | "External Verifier" | | not printed | bond document | 2027-02-01 | | | |
| external_reviewer | "limited assurance" | | Sample Audit LLP | later report or notice | 2029-04-30 | later | 6 | "limited assurance report of Sample Audit LLP" |
| listing_venue | | | Example Exchange regulated market | bond document | 2027-03-10 | | 7 | "Application has been made for the Notes to be admitted to trading on Example Exchange regulated market" |
| governing_law | | | English law | bond document | 2027-02-01 | | 40 | "are governed by English law" |
| governing_law | | | subject to compliance with Example Land law | bond document | 2027-02-01 | | 40 | "Condition 14 is subject to compliance with Example Land law." |
| coupon_at_issue | | | 3.000 per cent. per annum | bond document | 2027-03-10 | | 3 | "Rate of Interest: 3.000 per cent. per annum" |
| notes_status | | | direct, unconditional and unsecured obligations | bond document | 2027-02-01 | | 38 | "constitute direct, unconditional and unsecured obligations" |
| trustee_or_fiscal_agent | "Fiscal Agent" | | Gamma Example Trust Ltd | bond document | 2027-02-01 | | 17 | "Fiscal Agent: Gamma Example Trust Ltd" |

The `not printed` row has no page and no quote (G7). Its note, which the table does not show, reads: "Final terms and base prospectus read. The role External Verifier is defined as any qualified provider; no name is printed."

Reading the example: the reviewer's name appears only in a report dated two years after issue, so it is entered as a "later" row next to the `not printed` row from the terms, and the Method does not say that Sample Audit LLP is the "External Verifier" of the terms. The base prospectus's list of programme dealers (not shown) is not entered.

## Alternatives or what is not added

- **Holders or investors of a bond.** Not added. No public source lists them for a bond: a clearing system holds the register, and the figures that issuers publish are the allocation statements of a placement, which are not holdings. A list built from third-party data would have no page to check.
- **Shareholders of the issuer.** Not added. They are not about the bond, and they change over time, so a record made on one date would be out of date before it is read.
- **Ratings.** Not added. A rating changes, belongs to the rating agency and has its own licence terms, and is not a fact about the bond's terms.
- **Managers as a free-text note on the instrument.** Simpler, but it loses the order, the role label and the page for each name, and it cannot be read in the same way twice.
- **Taking the facts from a data vendor or a listing venue's page.** Gives full coverage, but the value would have no page in a document the editor reads, and the two readings and the quote check (E.6) could not be applied.
- **Adding all facts at once for all bonds.** Larger than needed. The proposal lets each field be entered where a document prints it and left `not printed` where it does not.

## Effects

**How the facts are shown.** As facts, each with its page reference, next to the instrument.
- What E.9 says: "No per-issuer totals, and no colour, icon or order that ranks labels." E.9 does not mention banks, reviewers, trustees or venues.
- The new rule proposed here: no ranking of banks, trustees, reviewers or venues; no totals or counts per bank, per reviewer, per trustee or per venue; no league tables; where the same bank appears in many records, the ledger does not add them up. This rule is new. It is proposed in this proposal and is added to E.9 ("Reporting") if the proposal takes effect.
- The label in E.9 ("Provisional. Read first by an AI system and checked by one editor. Not yet checked by a second person.") is a label for counts. This proposal publishes no counts of these facts. As a separate sentence of this proposal, each fact shown carries the same label.

**When the facts are shown.** Only after this proposal is in force and after the editor's check of the field at the page. Until then none of these fields is in a release.

**What changes in the files of the project.**
- The data dictionary and the schema: the new table `instrument_facts` with the fields and allowed forms above. The checks script gets checks for the allowed `fact_type` and `source_kind` values, for `named_at` (only on the two types, only with a name), for the date form of `source_date`, and for the stored value `not printed` (which must have no page and no quote). Because `party_lei` ends in `_lei`, the existing LEI check applies to it. In `sources`, `doc_type` gets four more values that these facts need: securities note; supplement; second-party opinion; issuer notice (bond terms are covered by "terms"). The registered hashes of these files change and the new hashes are recorded with the release.
- A row in the deviations log with date, what changed and why.
- Existing records: none change, and no record is re-checked. The facts are added only for instruments that are already in the record.
- The Method text: three existing places get an added sentence. E.2 ("Source records") gets the sentence of G4 on quotes. E.9 ("Reporting") gets the new rule and the label sentence above. E.10.10 gets the clause of G6 on the provider named in a bond document. A short paragraph under the sources rule points to this proposal's definitions.
- P-006: its exception for "LEI not found" would be extended by one sentence (G5). If P-006 is not adopted, `party_lei` stays empty where no match is found.

## When it takes effect

Not before the comment period ends and the written outside comment required by the Method (Appendix C, "Method changes") is received. Posted on 2 December 2026, the comment period ends on 16 December 2026. No outside comment is on file for this proposal at posting. The fields are optional, so a release can go out without them; no release is held for this proposal.

## Open questions for comment

1. Should the managers be entered for all bonds, or only for those whose final terms or prospectus print a list for the tranche, with programme dealers always left out?
2. Is the role label as printed enough, or does a reader need a short plain-language gloss for each label (and who would write it)?
3. Should "listing venue" show an application and an admission as two fields, or one field with the words as printed, as proposed here?
4. Should a second-party opinion provider that is named only in a framework or an opinion dated before issue (not in the bond's own document) be entered, as proposed in item 2, or only when the bond's document names it?
5. Is it right to keep the Masse representative, the trustee and the representative of holders under one field with the label as printed, or should they be separate fields?
6. Should a reviewer named only later (G3) be shown next to the `not printed` row from the terms, or only after the editor has checked that the later party did the work for this bond?
7. Is the exclusion of ratings, holders and shareholders right, or does a reader need any of them from a public source that this proposal has not considered?
8. Who can give the written outside comment, and by what date? Appendix C gives a named academic reader or the auditor as examples, but the record's own text says Release 2027.1 has no outside person and its auditor is an AI model.
9. Is the new rule against counts and rankings per bank, reviewer, trustee or venue right, or should such counts be allowed with the "Provisional" label?
10. Do structuring agents and advisors belong in the manager field with their printed label, as proposed, or in a field of their own?
11. Is it right to treat a second-party opinion provider named in a bond document as a named external reviewer for E.10.10 (G6), so that its saved opinion can be the source for its own name?
