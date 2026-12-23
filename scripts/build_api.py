#!/usr/bin/env python3
"""Writes docs/api/v1/ from the two published lists and api/profiles.json. No network.

The API holds what the site already shows, plus the company profiles. It never holds a status:
statuses come with Release 2027.1.
"""
import csv, json, shutil
from api_common import ROOT, slug, published

LICENCE = ('Project data: CC BY 4.0, cite Ismet Alp Ceylan, Open Promise Ledger, https://openpromise.org. '
           'Quotes from issuer documents stay with their rights holders. Company profile data from GLEIF and Wikidata is CC0; chief executive names were looked up on company websites, each with its source.')
PROFILE_NOTE = ('Company profiles are outside data from GLEIF, Wikidata and, for chief executive names, company websites. They are not part of the Ledger\'s records '
                'and the editor has not checked them. Employee counts and names can be out of date, and a count can cover '
                'the parent company only or the whole group. A profile describes the legal entity named in legal_name, '
                'which can be a subsidiary of the company.')

def build(out=ROOT / 'docs' / 'api' / 'v1'):
    main_list, ai_list = published()
    profiles = json.load(open(ROOT / 'api' / 'profiles.json'))
    bonds = {}
    for b in main_list['bonds']:
        bonds[b['isin']] = {'isin': b['isin'], 'company_id': slug(b['issuer']), 'issuer': b['issuer'], 'type': b['type'],
                            'country': b['country'], 'issue_date': None, 'maturity_date': None, 'stage': b['stage'],
                            'read_by': 'Phase 1 records', 'checked_by_editor': None, 'status': None,
                            'targets': b['promises'], 'quoted_lines': []}
    for b in ai_list['bonds']:
        e = bonds.setdefault(b['isin'], {'isin': b['isin'], 'company_id': slug(b['issuer']), 'issuer': b['issuer'], 'type': b['type'],
                                         'country': None, 'stage': b['stage'], 'read_by': 'AI system',
                                         'checked_by_editor': False, 'status': None, 'targets': [], 'quoted_lines': []})
        e['issue_date'], e['maturity_date'] = b.get('issue_date'), b.get('maturity_date')
        e['quoted_lines'] = b['lines']
    ids = {}
    for b in sorted(bonds.values(), key=lambda b: (b['issuer'].isupper(), b['issuer'])):
        # the two lists can write one name in different capitals; any other clash stops the build
        if ids.setdefault(b['company_id'], b['issuer']).casefold() != b['issuer'].casefold():
            raise SystemExit('two issuers share the id ' + b['company_id'])
    names = {}
    for b in bonds.values():
        names.setdefault(b['company_id'], set()).add(b['issuer'])
    companies = []
    for cid, name in sorted(ids.items()):
        own = sorted((b for b in bonds.values() if b['company_id'] == cid), key=lambda b: b['isin'])
        countries = sorted({b['country'] for b in own if b['country']})
        companies.append({'id': cid, 'name': name, 'countries': countries, 'profile': next((profiles[n] for n in sorted(names[cid]) if n in profiles), None),
                          'summary_of_promises': {'bonds': len(own), 'targets': sum(len(b['targets']) for b in own),
                                                  'quoted_lines': sum(len(b['quoted_lines']) for b in own)},
                          'bonds': own})
    head = {'version': 1, 'licence': LICENCE,
            'status_note': main_list['note'], 'profile_note': PROFILE_NOTE,
            'ai_read_note': ai_list['note']}
    if out.exists():
        shutil.rmtree(out)
    (out / 'companies').mkdir(parents=True)
    (out / 'bonds').mkdir()

    def put(path, obj):
        with open(out / path, 'w', encoding='utf-8') as f:
            json.dump(obj, f, indent=1, ensure_ascii=False)
            f.write('\n')

    index = [{'id': c['id'], 'name': c['name'], 'countries': c['countries'], **c['summary_of_promises'],
              'url': 'companies/%s.json' % c['id']} for c in companies]
    put('index.json', {**head, 'companies': len(companies), 'bonds': len(bonds),
                       'files': ['companies.json', 'companies/{id}.json', 'bonds/{isin}.json', 'all.json', 'companies.csv']})
    put('companies.json', {**head, 'companies': index})
    put('all.json', {**head, 'companies': companies})
    for c in companies:
        put('companies/%s.json' % c['id'], {**head, **c})
    for isin, b in bonds.items():
        put('bonds/%s.json' % isin, {**head, **b})
    with open(out / 'companies.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(['id', 'name', 'legal_name', 'lei', 'headquarters_city', 'headquarters_country_code', 'sector',
                    'employees', 'employees_as_of', 'ceo', 'bonds', 'targets', 'quoted_lines'])
        for c in companies:
            p = c['profile'] or {}
            hq, em, ceo, sec = (p.get(k) or {} for k in ('headquarters', 'employees', 'ceo', 'sector'))
            row = [c['id'], c['name'], p.get('legal_name'), p.get('lei'), hq.get('city'), hq.get('country_code'),
                   '; '.join(sec.get('names', [])), em.get('count'), em.get('as_of'), ceo.get('name'),
                   *c['summary_of_promises'].values()]
            w.writerow(["'" + v if isinstance(v, str) and v.startswith(('=', '+', '-', '@', '\t', '\r')) else v for v in row])
    return len(companies), len(bonds)

if __name__ == '__main__':
    print('companies %d, bonds %d' % build())
