import json, unittest
from pathlib import Path
from data import DISEASES,YEARS,selected_counts,NAT_DF
from report import generate_report
class Coverage(unittest.TestCase):
    def test_all_selections(self):
        geo=json.loads(Path("kenya-counties.geojson").read_text(encoding="utf8"))
        names={r['properties']['COUNTY'] for r in geo['features']}
        self.assertEqual(len(names),47)
        for d in DISEASES:
            for y in YEARS:
                rows=selected_counts(d,y)
                self.assertEqual(set(rows.boundary),names)
                self.assertEqual(rows.cases.sum(),NAT_DF.query('disease == @d and year == @y').cases.item())
                self.assertTrue(generate_report(rows,d,y).startswith(b'%PDF'))
