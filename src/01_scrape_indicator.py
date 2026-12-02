"""CodeAlpha Task 1: polite HTML table scraper for IT.NET.USER.ZS country pages.

These pages display annual World Bank/ITU series in a small HTML table.
Run: python src/01_scrape_indicator.py --delay 1.5
The pre-packaged CSV uses manually verified public table figures, not a claimed
live scrape; running this module creates an independently fetched comparison.
"""
from pathlib import Path
import argparse, csv, re, time
import requests
from bs4 import BeautifulSoup
from urllib.robotparser import RobotFileParser

ROOT=Path(__file__).resolve().parents[1]
BASE='https://api.agentdatahub.de'
BASE_PATH='/datasets/wb.IT.NET.USER.ZS/'
USER_AGENT='CodeAlpha-EducationalResearch/1.0 (noncommercial, one-request-per-country)'
COUNTRIES=['IN','US','CN','BR','ID','ZA','GB','DE','JP','MX','BD','VN','KR','CA','AU','FR','TR']


def parse_country_page(html,code):
    soup=BeautifulSoup(html,'html.parser')
    heading=soup.find(['h1','h2'],string=re.compile(r'Individuals using the Internet',re.I))
    if not heading:
        raise ValueError(f'{code}: indicator heading not found')
    title=heading.get_text(' ',strip=True)
    if ':' not in title:
        raise ValueError(f'{code}: country name cannot be found in heading')
    country=title.split(':',1)[-1].strip()
    if not country:
        raise ValueError(f'{code}: empty country heading')
    table=soup.find('table')
    if table is None:raise ValueError(f'{code}: no HTML table')
    result=[]
    for tr in table.find_all('tr'):
        cols=[c.get_text(' ',strip=True) for c in tr.find_all(['td','th'])]
        if len(cols)<2 or not re.fullmatch(r'20\d\d',cols[0]):continue
        value=cols[1].replace('%','').replace(',','').strip()
        try:value=float(value)
        except ValueError:continue
        if not 0<=value<=100:raise ValueError(f'{code}: out-of-range value')
        year=int(cols[0]);
        if 2019<=year<=2025:
            result.append({'country_code':code,'country':country,'year':year,
                           'internet_users_pct':value,'source_page':BASE+BASE_PATH+code.lower()})
    if not result:raise ValueError(f'{code}: no numeric rows for 2019–2025; site markup may have changed')
    if len(set(r['year'] for r in result))!=len(result):raise ValueError(f'{code}: duplicate years')
    return result


def run_scrape(delay=1.5,output=None):
    if delay<1:raise ValueError('Minimum polite delay: 1 second')
    url=BASE+BASE_PATH
    rp=RobotFileParser();rp.set_url(BASE+'/robots.txt')
    try:rp.read()
    except Exception as e:raise RuntimeError('Cannot read robots.txt; aborting to avoid unauthorized crawling') from e
    if not all(rp.can_fetch(USER_AGENT,url+c.lower()) for c in COUNTRIES):
        raise RuntimeError('Site robots.txt does not permit one or more pages; stopped')
    ses=requests.Session();ses.headers.update({'User-Agent':USER_AGENT})
    found=[]
    for i,code in enumerate(COUNTRIES):
        if i:time.sleep(delay)
        r=ses.get(url+code.lower(),timeout=25)
        r.raise_for_status()
        parsed=parse_country_page(r.text,code)
        print(f'{code}: {len(parsed)} recent annual records')
        found.extend(parsed)
    output=Path(output or ROOT/'data'/'internet_users_live_scrape.csv')
    output.parent.mkdir(parents=True,exist_ok=True)
    with output.open('w',newline='',encoding='utf-8') as f:
        writer=csv.DictWriter(f,fieldnames=['country_code','country','year','internet_users_pct','source_page'])
        writer.writeheader();writer.writerows(found)
    print(f'Live results: {len(found)} rows -> {output}')

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--delay',type=float,default=1.5)
    ap.add_argument('--output',type=str,default=None)
    args=ap.parse_args();run_scrape(args.delay,args.output)
