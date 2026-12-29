import json
import unittest
from pathlib import Path
from data import DATA, COUNTIES, LABELS, ranking
from county_map import render, paths
from report import generate_report

class SurveyTests(unittest.TestCase):
    def test_coverage(self):
        self.assertEqual(COUNTIES.shape,(47,10))
        self.assertTrue(DATA[list(LABELS)].apply(lambda x:x.between(0,100)).all().all())
        self.assertTrue((DATA.persons>0).all())
        self.assertEqual(DATA.loc["Kenya","persons"],142026)

    def test_categories(self):
        for group in (["water_basic","water_limited","water_unimproved","surface"],
                      ["sanitation_basic","sanitation_limited","sanitation_unimproved","open_defecation"]):
            self.assertLessEqual((DATA[group].sum(axis=1)-100).abs().max(),.21)

    def test_published_values(self):
        self.assertEqual(DATA.loc["Mombasa",list(LABELS)[:3]].tolist(),[52.4,72.6,46.5])
        self.assertEqual(DATA.loc["Kenya",list(LABELS)[:3]].tolist(),[67.9,65.2,40.9])
        self.assertEqual(DATA.loc["Nairobi","water_basic"],98.6)
        for key in LABELS:
            self.assertAlmostEqual(COUNTIES[key].dot(COUNTIES.persons)/COUNTIES.persons.sum(),DATA.loc["Kenya",key],delta=.1)

    def test_rank_and_map(self):
        g=paths(json.loads(Path(__file__).with_name("kenya-counties.geojson").read_text()))
        for key in LABELS:
            order=ranking(key)
            self.assertTrue(order[key].is_monotonic_decreasing)
            self.assertEqual(set(order.county),set(COUNTIES.index))
            self.assertEqual(render(g,COUNTIES[key],"Mombasa").count("<path "),47)
            self.assertEqual(order.gap_pp.tolist(),(order[key]-DATA.loc['Kenya',key]).round(1).tolist())

    def test_briefs(self):
        for key in LABELS:
            for county in ("Murang'a","Elgeyo Marakwet","Nairobi"):
                self.assertTrue(generate_report(county,key).startswith(b"%PDF"))
