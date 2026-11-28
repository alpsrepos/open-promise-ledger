# Protocol registration: Open Promise Ledger, phase 1

Registration DOI: 10.5281/zenodo.24626289 (all versions 10.5281/zenodo.24626288), published 28 November 2026. The deposited copy of this file is the registered text; this line was added afterwards.

Registered on 28 November 2026 by Ismet Alp Ceylan (ORCID 0000-0001-7478-6227), after the pilot and before any wave 1 reading. Frame and order: 10.5281/zenodo.24572399 (v1) and 10.5281/zenodo.24609072 (v2). After registration, a change to the Method needs a public proposal and 14 days for comment (Appendix C).

## What is registered
1. The Method, METHOD.md, version 1.0, with its sha256.
2. The frozen extraction prompt, protocol/extraction-prompt.md, version 1.0, with its sha256, and the fixed message inside it.
3. The model identifier as shown: claude-opus-5-5 (Claude, by Anthropic), for both readings; route: agent tasks inside one Claude project in one account, each reading in a fresh context, no web search and no connectors; account settings recorded with dated screenshots at the start of the extraction period.
4. The check panel models: value check and adversarial check claude-sonnet-5-5; blind re-reading claude-fable-5-2; blind status check claude-haiku-5-5. No panel check is run by the reading model.
5. The data dictionary (dictionary/schema.json) and every script, by sha256 (protocol/frozen-hashes.txt, written by scripts/freeze.py).
6. The seed (34261217380905), the order file's sha256 (eedf099b0211b2c1b336ceb2a8a6dd486fc8fbf9eedb477236294a16da1e512c, frame/REGISTRATION.md) and the pilot groups: the first three in-scope groups in the order, at positions 2, 3 and 4 of order.csv (names published with the release; order.csv is restricted with the frame). Screening reached position 14 before registration; positions 1 and 6 and 9 to 12 are out of scope, position 13 is "documents not obtained" for now, and positions 5, 7, 8 and 14 are in scope or pending and belong to wave 1. The pilot records were confirmed by the editor and frozen on 28 November 2026 (sha256 of the archive 911eb87bc663d258d9714b3eedfa67fc13f2c0992eaf4411442fc5b4567d9c32); pilot lines are excluded from the agreement figures.
7. The statistics plan: Method E.7 (blind coding, validation of the AI reading with the marks 90 per cent, 90 per cent and zero, effect of the editor's check) and E.9 (inference, reporting); exact Clopper-Pearson intervals; Krippendorff's nominal alpha and Gwet's AC1 for status; issuer-clustered bootstrap with 10,000 resamples once the random sample has ten groups, plain counts before that; 270-day fallback deadline with a 365-day sensitivity count (scripts/stats.py).
8. The planted-error test: before the pilot and after every ten instruments, six planted errors; the share caught by scripts and value check is reported; below five of six, the panel prompts are revised on the development set only.
9. The deviations logged up to registration (protocol/deviations.md) and the development runs (protocol/dev-runs.md).
10. Timeline: notices on 9 December 2026, reply period of 15 working days with the clock paused from 15 December 2026 to 6 January 2027 (replies by 21 January 2027), release on 22 January 2027 (Release 2027.1). If notices go out later, the release moves by the same number of working days.

## Hashes
```
44bc6a6519069c8443263645897d5c50a071511ab74eab62b5db4bce095587cb  METHOD.md
c2607843d0cfa5d6f19b11e04be3c36be6e1b69d54b85798553010662560f6ee  protocol/extraction-prompt.md
77dfdc00d8a6bea653328db1c940e1be4316ef42f93aa3d73a2a95892a399407  dictionary/schema.json
e492813fb482833927c145f4d58c180c55be0f541c792ee22d67661366acf86a  dictionary/data-dictionary.md
5684761e6d51d90b28def59307241fe09ac0510c1cf476973b6f0a809d1dd5e4  scripts/checks.py
3edcd1fc435ecb50c6bf8a78b9e75ec92d95a1394575527217849e6ba23f58d8  scripts/quote_check.py
815e6d191ddf1a1b3eb9cc859800a2c4e22af43430b4d3c5ae24c494e75b22d2  scripts/readings.py
2e673b63eb6e769a093e3374ef0ef9252e82c7ecfccfb18457c5eeeabb397d0b  scripts/compare.py
ab1ee103c009e1dba4460a91a8a2f1933a0f4b77c5407a7fc29285cd9c23e2e2  scripts/panel.py
89d2dbbd0b9066cdd113cb47905ff980b243408c4c881cb628eec4d0ee0b1b39  scripts/stats.py
028ad5e1732af9339da7974cdf71a07c78120d1f72621bbd9f22f8642837df7e  scripts/order.py
5d9de6a06b597eeba3782c11564a3fbd2fa16f04afc85d4c0f67c3a0b8f1a536  scripts/build_pack.py
3e10eda032baa8d3a7326a4af95715bdf7973f914a3131e06a9b39b7fac11bb9  scripts/build_frame.py
413420e0e1ec7b0d972c80aeeec77441e500d7c3306f43c6e63742f36c5a6948  scripts/notice.py
71fea61282995be26553960e200979a0f2df61da7de12ec030f99cb32e4344ae  coder/CODER-INSTRUCTIONS.md
50dbbd08f14158cbf204d17139ce1a76d95f2da332d15e82ac915fa43dcb6337  auditor/AUDITOR-INSTRUCTIONS.md
```

## Editor rules decided before registration
- Website terms: a clause limiting reproduction or personal use, or a machine signal that refuses only AI training, is not a reservation for AI reading (editor decision, 28 November 2026).
- Doubtful issuer statements: the status still follows the statement under E.5; the line presents it as the issuer's claim and shows the editor's further investigation (other figures, perimeter, missing verification) in flags and conditions (28 November 2026).
- Model settings and account: protocol/ai-settings.md. AI blind coder claude-fable-5-2 and AI auditor claude-sonnet-5-5 (Method section 7, E.7); with no outside person, Release 2027.1 is labelled "AI reading not validated".

- Development runs (protocol/dev-runs.md, which names the pilot groups) are deposited by hash only until the release: sha256 cb7f1c44e568373dc8ff7064ed01e71f2047f60a9f249dfe3faf588428e49f74.
