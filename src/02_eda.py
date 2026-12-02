"""CodeAlpha Task 2: reproducible analysis of a selected 17-country internet-use panel.

Run from project root: python src/02_eda.py
No online requests are necessary for this analysis.
"""
from pathlib import Path
import json
import numpy as np
import pandas as pd

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/'data'/'internet_users_2019_2024.csv'


def clean_and_validate(path=SOURCE):
    data=pd.read_csv(path)
    required=['country_code','country','comparison_group','year','internet_users_pct','source_page']
    if not set(required).issubset(data):
        raise ValueError(f'Missing columns: {sorted(set(required)-set(data))}')
    if data[required].isna().any().any():
        raise ValueError('Missing values found in the selected panel')
    if data.duplicated(['country_code','year']).any():
        raise ValueError('Duplicate country-year records')
    if not data['internet_users_pct'].between(0,100).all():
        raise ValueError('Internet-use percentage outside 0–100')
    if not set(data.year)==set(range(2019,2025)):
        raise ValueError('Expected six years: 2019–2024')
    if not all(data.groupby('country_code').year.nunique()==6):
        raise ValueError('Not every selected country has six annual observations')
    if len(data)!=102 or data.country_code.nunique()!=17:
        raise ValueError('Expected exactly 102 observations from 17 countries')
    data['year']=data['year'].astype('int64')
    data['internet_users_pct']=pd.to_numeric(data['internet_users_pct'])
    return data.sort_values(['country','year']).reset_index(drop=True)


def analyze(data):
    wide=data.pivot(index='country',columns='year',values='internet_users_pct')
    changes=(wide[2024]-wide[2019]).sort_values(ascending=False)
    full=data.groupby('year')['internet_users_pct'].agg(['mean','median','std','min','max']).round(6)
    summary={
        'indicator':'World Bank IT.NET.USER.ZS (ITU origin)',
        'scope':'Selected 17-country convenience panel; NOT a global population estimate',
        'years':[2019,2020,2021,2022,2023,2024],
        'n_countries':int(data.country_code.nunique()),
        'n_observations':int(len(data)),
        'missing_cells':int(data.isna().sum().sum()),
        'duplicate_country_years':int(data.duplicated(['country_code','year']).sum()),
        'unweighted_sample_median_2019':float(full.loc[2019,'median']),
        'unweighted_sample_median_2024':float(full.loc[2024,'median']),
        'unweighted_sample_mean_2019':float(full.loc[2019,'mean']),
        'unweighted_sample_mean_2024':float(full.loc[2024,'mean']),
        'median_country_change_2019_2024_pp':float(changes.median()),
        'countries_growing_2019_2024':int((changes>0).sum()),
        'countries_declining_2019_2024':int((changes<0).sum()),
        'largest_gain_country':str(changes.index[0]),
        'largest_gain_pp':float(changes.iloc[0]),
        'largest_decline_country':str(changes.index[-1]),
        'largest_decline_pp':float(changes.iloc[-1]),
        'india_2019':float(wide.loc['India',2019]),
        'india_2024':float(wide.loc['India',2024]),
        'india_change_pp':float(changes.loc['India']),
        'china_2022_2023_change_pp':float(wide.loc['China',2023]-wide.loc['China',2022]),
        'yearly_sample_statistics':{str(k):{j:float(v) for j,v in vals.items()} for k,vals in full.to_dict(orient='index').items()},
        'notes':['Changes are percentage points, not percent growth rates.',
                 'Sample mean/median unweighted by country population.',
                 'The 2025 reference is deliberately excluded due to incomplete coverage.',
                 'Source revisions, changes in measurement, and irregular country trends require caution.'],
    }
    change_table=pd.DataFrame({'country':changes.index,'change_pp':changes.values,
                               'pct_2019':[wide.loc[x,2019] for x in changes.index],
                               'pct_2024':[wide.loc[x,2024] for x in changes.index]})
    return summary,change_table,full


def main():
    data=clean_and_validate()
    summary,changes,yearly=analyze(data)
    out=ROOT/'outputs';out.mkdir(exist_ok=True)
    (out/'analysis_summary.json').write_text(json.dumps(summary,indent=2,ensure_ascii=False),encoding='utf-8')
    changes.round(6).to_csv(out/'country_changes_2019_2024.csv',index=False)
    yearly.to_csv(out/'yearly_sample_statistics.csv')
    print(f"Validated {summary['n_observations']} observations across {summary['n_countries']} countries (2019–2024)")
    print(f"2019 median {summary['unweighted_sample_median_2019']:.2f}%, 2024 median {summary['unweighted_sample_median_2024']:.2f}%")
    print(f"India change: {summary['india_change_pp']:+.2f} percentage points")
    print('Outputs saved to outputs/')

if __name__=='__main__':main()
