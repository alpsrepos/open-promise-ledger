# Data API

`docs/api/v1/` is written by `python3 scripts/build_api.py` from `docs/data/bonds.json`, `docs/data/ai-read.json` and `api/profiles.json`. Run it again whenever the site lists change; `tests/test_api.py` fails if the files are out of date.

`api/profiles.json` is written by `python3 scripts/build_profiles.py` (needs network), using the identifiers in `api/leis.json`.

`api/ceo.json` is kept by hand: each name was looked up on the company's own website on the date in `checked`. Look it up again before changing that date.

Employee counts come from Wikidata. A count can cover the parent company only or the whole group, including in `companies.csv`; counts dated before 2023 are left out.
