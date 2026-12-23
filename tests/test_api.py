"""The API files must match the published lists and never hold a status."""
import csv, json, sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'scripts'))
from api_common import ROOT, published
from build_api import build

def files(d):
    return {str(p.relative_to(d)): p.read_bytes() for p in sorted(Path(d).rglob('*')) if p.is_file()}

class Api(unittest.TestCase):
    def test_committed_files_are_current(self):
        with tempfile.TemporaryDirectory() as t:
            build(Path(t) / 'v1')
            self.assertEqual(files(Path(t) / 'v1'), files(ROOT / 'docs' / 'api' / 'v1'), 'run scripts/build_api.py')

    def test_every_published_bond_once_and_no_status(self):
        main_list, ai_list = published()
        want = {b['isin'] for b in main_list['bonds'] + ai_list['bonds']}
        data = json.load(open(ROOT / 'docs' / 'api' / 'v1' / 'all.json'))
        got = [b for c in data['companies'] for b in c['bonds']]
        self.assertEqual(sorted(b['isin'] for b in got), sorted(want))
        self.assertTrue(all(b['status'] is None for b in got))

    def test_csv_blank_cells_stay_blank(self):
        with open(ROOT / 'docs' / 'api' / 'v1' / 'companies.csv', encoding='utf-8', newline='') as f:
            self.assertFalse([r['id'] for r in csv.DictReader(f) if "'" in r.values()])

if __name__ == '__main__':
    unittest.main()
