import unittest
from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
root=Path(__file__).resolve().parents[1]
spec=spec_from_file_location('scraper',root/'src'/'01_scrape_indicator.py');scraper=module_from_spec(spec);spec.loader.exec_module(scraper)
class ParserTests(unittest.TestCase):
    def test_known_table(self):
        html='<html><h1>Individuals using the Internet (% of population): India</h1><table><tr><th>Period</th><th>Value (%)</th></tr><tr><td>2024</td><td>64.9434967</td></tr><tr><td>2023</td><td>60.25230026</td></tr></table></html>'
        d=scraper.parse_country_page(html,'IN');self.assertEqual(len(d),2)
        self.assertEqual(d[0]['country'],'India');self.assertAlmostEqual(d[0]['internet_users_pct'],64.9434967)
    def test_missing_heading_raises(self):
        with self.assertRaises(ValueError):scraper.parse_country_page('<table><tr><td>2024</td><td>70</td></tr></table>','IN')
    def test_out_of_range_rejected(self):
        html='<h1>Individuals using the Internet: Testland</h1><table><tr><td>2024</td><td>170</td></tr></table>'
        with self.assertRaises(ValueError):scraper.parse_country_page(html,'XX')
if __name__=='__main__':unittest.main()
