"""CodeAlpha Task 3: export PNG exhibits and a self-contained interactive dashboard.
Run from project root: python src/03_visualize.py
"""
from pathlib import Path
import sys
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'src'))
import importlib.util
spec=importlib.util.spec_from_file_location('eda',ROOT/'src'/'02_eda.py')
eda=importlib.util.module_from_spec(spec);spec.loader.exec_module(eda)
DATA=eda.clean_and_validate();SUMMARY,CHANGES,YEARLY=eda.analyze(DATA)
NAVY='#142c40';BLUE='#1c6686';TEAL='#008b80';GOLD='#cc934d';MUTED='#64788b';BG='#f7fafb'
FOCUS=['India','Bangladesh','Indonesia','China','United Kingdom','South Korea']
COLORS={'India':'#e5a048','Bangladesh':'#aa6090','Indonesia':'#258b9d','China':'#1c6686','United Kingdom':'#769b5d','South Korea':'#6e68af'}

def setup():
    plt.rcParams.update({'font.family':'DejaVu Sans','axes.spines.top':False,'axes.spines.right':False,'axes.labelcolor':NAVY,'text.color':NAVY,'xtick.color':MUTED,'ytick.color':MUTED,'axes.edgecolor':'#c9d6de','figure.facecolor':'white','axes.facecolor':'white','font.size':9,'savefig.facecolor':'white'})

def save(fig,name):
    (ROOT/'assets').mkdir(parents=True, exist_ok=True)
    fig.savefig(ROOT/'assets'/name,dpi=170,bbox_inches='tight',pad_inches=.16)
    plt.close(fig)

def charts_png():
    setup()
    fig,ax=plt.subplots(figsize=(11.2,5.15))
    for name in FOCUS:
        d=DATA[DATA.country==name]
        ax.plot(d.year,d.internet_users_pct,marker='o',linewidth=2.2,markersize=4.5,color=COLORS[name],label=name)
        ax.annotate(name,(2024,float(d.iloc[-1].internet_users_pct)),xytext=(6,0),textcoords='offset points',fontsize=8,va='center',color=COLORS[name])
    ax.set_xlim(2018.8,2025.85);ax.set_ylim(20,104);ax.set_xticks(range(2019,2025))
    ax.set_ylabel('Individuals using the Internet (% of population)')
    ax.grid(axis='y',alpha=.16)
    ax.set_title('Country trajectories: 2019–2024',fontsize=15,weight='bold',loc='left',pad=15)
    ax.text(0,1.015,'Six illustrative countries from the selected 17-country panel',transform=ax.transAxes,color=MUTED,fontsize=9)
    save(fig,'01_country_trajectories.png')

    s=CHANGES.sort_values('change_pp',ascending=True)
    fig,ax=plt.subplots(figsize=(10.6,6.1))
    bars=ax.barh(s.country,s.change_pp,color=[TEAL if v>=0 else '#bc6f62' for v in s.change_pp],height=.65)
    for b,val in zip(bars,s.change_pp):
        ax.text((val+.7) if val>=0 else (val-1.0),b.get_y()+b.get_height()/2,f'{val:+.1f} pp',va='center',ha='left' if val>=0 else 'right',fontsize=8,color=NAVY)
    ax.set_xlim(min(-10,float(s.change_pp.min())-6),max(41,float(s.change_pp.max())+7))
    ax.axvline(0,color=NAVY,linewidth=.6)
    ax.grid(axis='x',alpha=.15)
    ax.set_xlabel('2019 to 2024 change (percentage points)')
    ax.set_title('Internet-use change by country',fontsize=15,weight='bold',loc='left',pad=12)
    fig.tight_layout()
    save(fig,'02_country_change.png')

    s=CHANGES.sort_values('pct_2024',ascending=True)
    fig,ax=plt.subplots(figsize=(10.6,6.5))
    y=np.arange(len(s))
    ax.hlines(y,s.pct_2019,s.pct_2024,color='#c5d8df',lw=2)
    ax.scatter(s.pct_2019,y,s=43,color='#a9b7c1',label='2019',zorder=3)
    ax.scatter(s.pct_2024,y,s=58,color=TEAL,label='2024',zorder=4)
    ax.set_yticks(y,s.country);ax.set_xlim(8,105);ax.set_xlabel('Internet use (% of population)');ax.grid(axis='x',alpha=.14)
    ax.set_title('2019 vs 2024: country-level comparison',fontsize=15,weight='bold',loc='left',pad=12)
    ax.legend(frameon=False,loc='lower right',ncol=2)
    fig.tight_layout();save(fig,'03_dumbbell_comparison.png')

    fig,ax=plt.subplots(figsize=(9.8,5.2))
    for _,r in CHANGES.iterrows():
        color=GOLD if r.country=='India' else TEAL if r.change_pp>=0 else '#b46f6e'
        ax.scatter(r.pct_2019,r.change_pp,s=72 if r.country=='India' else 36,color=color,alpha=.85)
    for name,offset in [('India',(6,3)),('Japan',(5,-12)),('South Korea',(-63,3)),('China',(5,4)),('Bangladesh',(6,-8)),('United Kingdom',(-89,-13))]:
        r=CHANGES.set_index('country').loc[name]
        ax.annotate(name,(r.pct_2019,r.change_pp),textcoords='offset points',xytext=offset,fontsize=8,color=NAVY)
    ax.axhline(0,lw=.8,color='#8496a1');ax.grid(alpha=.14)
    ax.set_xlabel('Starting internet-use share, 2019 (%)')
    ax.set_ylabel('Change from 2019 to 2024 (percentage points)')
    ax.set_title('Starting level versus subsequent change',fontsize=15,weight='bold',loc='left',pad=12)
    save(fig,'04_baseline_vs_change.png')

    fig,ax=plt.subplots(figsize=(10.2,4.8))
    vals=[DATA[DATA.year==y].internet_users_pct.values for y in range(2019,2025)]
    bp=ax.boxplot(vals,patch_artist=True,tick_labels=[str(y) for y in range(2019,2025)],widths=.55,showfliers=True)
    for p in bp['boxes']:p.set_facecolor('#d8eeeb');p.set_edgecolor(TEAL)
    for med in bp['medians']:med.set_color(GOLD);med.set_linewidth(2)
    ax.set_ylabel('Internet use (% of population)');ax.set_ylim(15,105);ax.grid(axis='y',alpha=.15)
    ax.set_title('Distribution of country observations (17 countries)',fontsize=15,weight='bold',loc='left',pad=12)
    fig.tight_layout();save(fig,'05_distribution.png')

def build_html():
    from dashboard_build import build_dashboard
    build_dashboard()

def main():
    charts_png()
    build_html()
    print('Generated 5 PNG charts plus a lightweight standalone dashboard')

if __name__ == '__main__':
    main()
