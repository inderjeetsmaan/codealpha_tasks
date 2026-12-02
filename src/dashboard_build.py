"""Write a fast dependency-free offline dashboard (SVG + vanilla JS)."""
from pathlib import Path
import json
import pandas as pd

ROOT=Path(__file__).resolve().parents[1]

def build_dashboard():
    df=pd.read_csv(ROOT/'data'/'internet_users_2019_2024.csv')
    lines=[]
    for name,g in df.groupby('country'):
        g=g.sort_values('year')
        vals=[round(float(x),6) for x in g.internet_users_pct]
        lines.append({'name':name,'code':str(g.country_code.iloc[0]),'region':str(g.comparison_group.iloc[0]),'values':vals,
                      'change':round(vals[-1]-vals[0],6),'source':str(g.source_page.iloc[0])})
    data_json=json.dumps(lines,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')
    template=(ROOT/'src'/'dashboard_template.html').read_text(encoding='utf-8')
    template=template.replace('/*__COUNTRY_DATA__*/',data_json)
    (ROOT/'outputs'/'interactive_dashboard.html').write_text(template,encoding='utf-8')
    print('Generated lightweight offline HTML dashboard, %d bytes'%(ROOT/'outputs'/'interactive_dashboard.html').stat().st_size)

if __name__=='__main__':build_dashboard()
