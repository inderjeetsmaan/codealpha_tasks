import sys,unittest
from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
root=Path(__file__).resolve().parents[1]
spec=spec_from_file_location('eda',root/'src'/'02_eda.py');eda=module_from_spec(spec);spec.loader.exec_module(eda)
class DataQualityTests(unittest.TestCase):
    def test_rows_and_years(self):
        d=eda.clean_and_validate();self.assertEqual(len(d),102);self.assertEqual(d.country_code.nunique(),17)
        self.assertEqual(sorted(d.year.unique()),list(range(2019,2025)))
    def test_india_change(self):
        d=eda.clean_and_validate();s,c,y=eda.analyze(d)
        self.assertAlmostEqual(s['india_change_pp'],64.9434967-29.52350044,places=6)
    def test_duplicates_rejected(self):
        import pandas as pd,tempfile
        d=eda.clean_and_validate();bad=pd.concat([d,d.iloc[:1]],ignore_index=True)
        with tempfile.TemporaryDirectory() as t:
            p=Path(t)/'bad.csv';bad.to_csv(p,index=False)
            with self.assertRaises(ValueError):eda.clean_and_validate(p)
    def test_values_bounded(self):
        d=eda.clean_and_validate();self.assertTrue(d.internet_users_pct.between(0,100).all())
if __name__=='__main__':unittest.main()
