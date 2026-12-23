#!/usr/bin/env python3
"""Fetches company facts from GLEIF and Wikidata (both CC0) into api/profiles.json.

Needs api/leis.json ({issuer label: [LEI, ...]}). Companies are matched by LEI only, never by name.
A label with more than one LEI covers more than one legal entity, so it gets no profile.
Chief executives are not taken from Wikidata, which often lacks the end of a term: they come from api/ceo.json,
a list in which each name was looked up on the company's own website on the date given.
"""
import json, datetime, urllib.parse, urllib.request
from api_common import ROOT

OLDEST_COUNT = '2023-01-01'  # older employee counts are left out

AGENT = {'User-Agent': 'OpenPromiseLedger/0.1 (https://openpromise.org; editor@openpromise.org)'}

def get(url):
    return json.load(urllib.request.urlopen(urllib.request.Request(url, headers=AGENT), timeout=60))

def gleif(leis):
    out = {}
    for i in range(0, len(leis), 100):
        part = leis[i:i + 100]
        url = 'https://api.gleif.org/api/v1/lei-records?page%5Bsize%5D=100&filter%5Blei%5D=' + ','.join(part)
        for r in get(url)['data']:
            e = r['attributes']['entity']
            hq = e.get('headquartersAddress') or {}
            out[r['id']] = {'legal_name': e['legalName']['name'], 'city': hq.get('city'), 'country': hq.get('country')}
    return out

QUERY = '''SELECT ?lei ?item ?itemDescription ?industryLabel ?website ?employees ?employeesDate WHERE {
  VALUES ?lei { %s }
  ?item wdt:P1278 ?lei.
  OPTIONAL { ?item wdt:P452 ?industry. }
  OPTIONAL { ?item wdt:P856 ?website. }
  OPTIONAL { ?item p:P1128 ?es. ?es ps:P1128 ?employees; pq:P585 ?employeesDate. MINUS { ?es wikibase:rank wikibase:DeprecatedRank. } }
  SERVICE wikibase:label { bd:serviceParam wikibase:language "en". }
}'''

def wikidata(leis):
    q = QUERY % ' '.join('"%s"' % l for l in leis)
    rows = get('https://query.wikidata.org/sparql?format=json&query=' + urllib.parse.quote(q))['results']['bindings']
    out = {}
    for r in rows:
        v = {k: x['value'] for k, x in r.items()}
        o = out.setdefault(v['lei'], {'items': set(), 'description': None, 'industries': set(), 'website': set(), 'employees': set()})
        o['items'].add(v['item'].rsplit('/', 1)[1])
        o['description'] = o['description'] or v.get('itemDescription')
        label = v.get('industryLabel', '')
        if label and not (label[0] == 'Q' and label[1:].isdigit()):
            o['industries'].add(label)
        if v.get('website'):
            o['website'].add(v['website'])
        if v.get('employees'):
            o['employees'].add((v['employeesDate'][:10], int(float(v['employees']))))
    return out

def profile(lei, g, w, today):
    p = {'lei': lei, 'legal_name': g.get(lei, {}).get('legal_name'), 'summary': None, 'headquarters': None,
         'sector': None, 'website': None, 'employees': None, 'ceo': None, 'retrieved': today}
    x = g.get(lei)
    if x and (x['city'] or x['country']):
        p['headquarters'] = {'city': x['city'], 'country_code': x['country'], 'source': 'https://search.gleif.org/#/record/' + lei}
    y = w.get(lei)
    if not y or len(y['items']) != 1:        # two Wikidata entries for one LEI: take neither
        return p
    src = 'https://www.wikidata.org/wiki/' + next(iter(y['items']))
    if y['description']:
        p['summary'] = {'text': y['description'], 'source': src}
    if y['industries']:
        p['sector'] = {'names': sorted(y['industries']), 'source': src}
    if y['website']:
        p['website'] = {'url': sorted(y['website'])[0], 'source': src}
    recent = [e for e in y['employees'] if e[0] >= OLDEST_COUNT]
    if recent:
        date, n = max(recent)
        p['employees'] = {'count': n, 'as_of': date, 'source': src}
    return p

def main():
    leis = json.load(open(ROOT / 'api' / 'leis.json'))
    ceos = json.load(open(ROOT / 'api' / 'ceo.json'))
    single = sorted({v[0] for v in leis.values() if len(v) == 1})
    g, w = gleif(single), wikidata(single)
    today = datetime.date.today().isoformat()
    out = {name: profile(v[0], g, w, today) for name, v in sorted(leis.items()) if len(v) == 1 and not name.lower().endswith('entities')}
    for name, p in out.items():
        p['ceo'] = ceos.get(name)
    if missing := [l for l in single if l not in g]:
        print('not returned by GLEIF:', missing)
    json.dump(out, open(ROOT / 'api' / 'profiles.json', 'w'), indent=1, ensure_ascii=False)
    n = lambda k: sum(1 for p in out.values() if p[k])
    print(len(out), {k: n(k) for k in ('legal_name', 'headquarters', 'summary', 'sector', 'website', 'employees', 'ceo')})

if __name__ == '__main__':
    main()
