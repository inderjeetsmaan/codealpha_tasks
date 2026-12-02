"""Regenerate the evidence-backed CodeAlpha analytics PDF report: python build_report.py."""
from pathlib import Path
import json, html
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, Table, TableStyle, PageBreak, KeepTogether
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet,ParagraphStyle
from reportlab.lib.enums import TA_LEFT,TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm

ROOT=Path(__file__).resolve().parent
S=json.loads((ROOT/'outputs'/'analysis_summary.json').read_text())
OUT=ROOT/'CodeAlpha_Analytics_Submission_Report.pdf'
NAVY=colors.HexColor('#142C40');TEAL=colors.HexColor('#008B80');MUTED=colors.HexColor('#5D7184');LIGHT=colors.HexColor('#EDF5F6');LINE=colors.HexColor('#DCE7EB');GOLD=colors.HexColor('#C89048');WHITE=colors.white
styles=getSampleStyleSheet()
styles.add(ParagraphStyle(name='CoverEyebrowCustom',fontName='Helvetica-Bold',fontSize=10,leading=14,textColor=TEAL,spaceAfter=12))
styles.add(ParagraphStyle(name='CoverTitleCustom',fontName='Helvetica-Bold',fontSize=28,leading=32,textColor=NAVY,spaceAfter=14))
styles.add(ParagraphStyle(name='CoverSummaryCustom',fontName='Helvetica',fontSize=12,leading=18,textColor=MUTED,spaceAfter=18))
styles.add(ParagraphStyle(name='SectionCustom',fontName='Helvetica-Bold',fontSize=17,leading=22,textColor=NAVY,spaceAfter=10,spaceBefore=0))
styles.add(ParagraphStyle(name='SubCustom',fontName='Helvetica-Bold',fontSize=10.7,leading=15,textColor=TEAL,spaceAfter=7,spaceBefore=9))
styles.add(ParagraphStyle(name='ParaCustom',fontName='Helvetica',fontSize=9.2,leading=14.5,textColor=NAVY,spaceAfter=8))
styles.add(ParagraphStyle(name='SmallCustom',fontName='Helvetica',fontSize=8.1,leading=12.4,textColor=MUTED,spaceAfter=6))
styles.add(ParagraphStyle(name='CaptionCustom',fontName='Helvetica-Oblique',fontSize=7.5,leading=11,textColor=MUTED,spaceAfter=10))
styles.add(ParagraphStyle(name='ListCustom',fontName='Helvetica',fontSize=9,leading=14,leftIndent=12,firstLineIndent=-10,spaceAfter=7,textColor=NAVY))
W,H=A4
story=[]

def P(t,style='ParaCustom'):return Paragraph(t,styles[style])
def para(t,style='ParaCustom'):story.append(P(t,style))
def title(t):para(t,'SectionCustom')
def sub(t):para(t,'SubCustom')
def bullet(t):para('&#8226; '+t,'ListCustom')
def gap(h=5):story.append(Spacer(1,h*mm))
def page():story.append(PageBreak())
def fig(name,caption,maxh=100):
    from PIL import Image as PIL
    im=ROOT/'assets'/name
    w,h=PIL.open(im).size
    iw=min(178*mm,w/h*maxh*mm);ih=iw*h/w
    if ih>maxh*mm:ih=maxh*mm;iw=ih*w/h
    story.append(Image(str(im),width=iw,height=ih));para(caption,'CaptionCustom')
def tab(rows,widths=None):
    a=[]
    for i,row in enumerate(rows):
        a.append([P(html.escape(str(x)),'SmallCustom' if i>0 else 'SubCustom') for x in row])
    if widths is None:widths=[(178*mm)/len(rows[0])]*len(rows[0])
    table=Table(a,colWidths=widths,repeatRows=1,hAlign='LEFT')
    table.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),LIGHT),('VALIGN',(0,0),(-1,-1),'TOP'),('LINEBELOW',(0,0),(-1,0),.6,TEAL),('LINEBELOW',(0,1),(-1,-1),.3,LINE),('LEFTPADDING',(0,0),(-1,-1),7),('RIGHTPADDING',(0,0),(-1,-1),7),('TOPPADDING',(0,0),(-1,-1),6),('BOTTOMPADDING',(0,0),(-1,-1),6)]))
    story.append(table);gap(3)

def header_footer(canvas,doc):
    canvas.saveState()
    if doc.page>1:
        canvas.setStrokeColor(LINE);canvas.line(16*mm,H-18*mm,W-16*mm,H-18*mm)
        canvas.setFont('Helvetica-Bold',8);canvas.setFillColor(TEAL)
        canvas.drawString(16*mm,H-14*mm,'CODEALPHA  /  DATA ANALYTICS  /  DEC 2026')
    canvas.setStrokeColor(LINE);canvas.line(16*mm,15*mm,W-16*mm,15*mm)
    canvas.setFont('Helvetica',8);canvas.setFillColor(MUTED)
    canvas.drawString(16*mm,11*mm,'Inderjeet Singh Maan  |  Internet Adoption Monitor')
    canvas.drawRightString(W-16*mm,11*mm,f'{doc.page}')
    canvas.restoreState()

doc=SimpleDocTemplate(str(OUT),pagesize=A4,rightMargin=16*mm,leftMargin=16*mm,topMargin=22*mm,bottomMargin=20*mm,title='Internet Adoption Monitor 2019–2024 - CodeAlpha',author='Inderjeet Singh Maan')

# 1 - Cover
story.append(Spacer(1,29*mm))
para('CODEALPHA  /  DECEMBER 2026  /  TASKS 2–3 + SCRAPER PROTOTYPE','CoverEyebrowCustom')
para('Internet Adoption<br/>Monitor: 2019–2024','CoverTitleCustom')
para('A reproducible 17-country study of recent internet access, with data validation, HTML-collection code, exploratory analysis and interactive visualization.','CoverSummaryCustom')
row=[[P('17','CoverTitleCustom'),P('102','CoverTitleCustom'),P('2019–24','CoverTitleCustom')],
     [P('Selected countries','SmallCustom'),P('Annual observations','SmallCustom'),P('Comparable panel','SmallCustom')]]
t=Table(row,colWidths=[59*mm]*3,hAlign='LEFT')
t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),LIGHT),('LEFTPADDING',(0,0),(-1,-1),10),('TOPPADDING',(0,0),(-1,0),14),('BOTTOMPADDING',(0,-1),(-1,-1),13)]))
story.append(t);gap(14)
para('<b>Prepared by:</b> Inderjeet Singh Maan<br/><b>Internship:</b> CodeAlpha Virtual Data Analytics, 1–30 December 2026<br/><b>Underlying series:</b> World Bank WDI / ITU, indicator IT.NET.USER.ZS<br/><b>Source tables verified:</b> 3 December 2026','ParaCustom')
gap(3)
para('Evidence statement: The local analysis and visuals were executed and tested against the packaged source snapshot. The independent HTML scraper was implemented and unit-tested, but live network crawling has not been represented as completed.','SmallCustom')
page()

# 2 - problem, dataset, methods
title('01  /  Research question and design')
para('I chose internet adoption because access to digital services directly shapes how people study, work, and use software. The focus is not an abstract historical trend: it is recent country-level change that can be compared and reproduced from a published indicator.')
sub('Questions assessed')
bullet('How did reported internet-use shares change between 2019 and 2024 across a deliberately varied set of 17 countries?')
bullet('Did countries starting at lower penetration levels tend to record larger percentage-point increases?')
bullet('Where do anomalies and differences in data coverage limit confident interpretation?')
sub('Dataset and variables')
para('The ITU-derived World Bank series <b>IT.NET.USER.ZS</b> reports the percentage of individuals who used the Internet within the preceding three months. The analysis includes <b>17 countries × 6 years = 102 annual country-year rows</b>. Each source row contains a country identifier, descriptive comparison group, year, percentage, and link to the observed source table.')
sub('Why stop at 2024?')
para('The 2025 series is not complete for the selected countries. Comparing only countries with reported 2025 figures would change the sample, not simply extend the time axis. The comparable analysis therefore ends in 2024; a few available 2025 observations are documented separately and excluded from all estimates.')
sub('Data quality checks')
tab([['Test','Result'],['Country-year key uniqueness','0 duplicate records'],['Completeness in 2019–2024 panel','0 missing required values'],['Valid percentage range','All values between 0 and 100'],['Time coverage','6 years for every one of 17 countries']],[77*mm,101*mm])
para('All statistics shown in this report are <b>country-unweighted</b>. They are not population-weighted world estimates and the 17-country sample was not randomly selected.','SmallCustom')
page()

# 3 findings & trends
title('02  /  Trends in recent internet use')
fig('01_country_trajectories.png','Figure 1 — Six illustrative trajectories; values are observed annual country percentages.',maxh=95)
sub('Results from the common-year comparison')
para(f"Across the 17 selected countries, the <b>median country observation</b> changed from <b>{S['unweighted_sample_median_2019']:.2f}% (2019)</b> to <b>{S['unweighted_sample_median_2024']:.2f}% (2024)</b>. This describes the sample of countries, not the share of the world's population online.")
para(f"India moved from <b>{S['india_2019']:.2f}%</b> to <b>{S['india_2024']:.2f}%</b>, or <b>+{S['india_change_pp']:.2f} percentage points</b>. Bangladesh and Indonesia also recorded substantial increases within the same period. Low starting penetration does not, by itself, establish the reason for growth.")
sub('Percentage points vs percentage growth')
para('Subtracting 2019 percentage from 2024 percentage yields a percentage-point change. For example, moving from 30% to 65% equals a 35 percentage-point increase; it is not the same as a 35% relative increase. All ranking exhibits use percentage points.')
page()

# 4 comparisons
title('03  /  Country change ranking')
fig('02_country_change.png','Figure 2 — Country changes in percentage points from 2019 to 2024.',maxh=130)
para(f"In this panel, <b>{S['countries_growing_2019_2024']}</b> countries increased and <b>{S['countries_declining_2019_2024']}</b> declined. The largest positive observation was {html.escape(S['largest_gain_country'])} (+{S['largest_gain_pp']:.2f} pp); the largest negative was {html.escape(S['largest_decline_country'])} ({S['largest_decline_pp']:+.2f} pp).")
para('Rankings are descriptive. A large reported annual change can reflect revisions, surveys and measurement differences as well as genuine shifts in use; unusual series should be verified before interpretation.','SmallCustom')
page()

# 5 levels + dispersion
title('04  /  Levels, dispersion and potential outliers')
fig('03_dumbbell_comparison.png','Figure 3 — 2019 and 2024 percentages for the 17 selected countries; not a population-weighted sample.',maxh=100)
fig('04_baseline_vs_change.png','Figure 4 — 2019 baseline versus subsequent percentage-point change; exploratory, not causal.',maxh=75)
para(f"The published China series changes by approximately <b>{S['china_2022_2023_change_pp']:.2f} percentage points from 2022 to 2023</b>. Japan's values also do not follow a steadily increasing path. Both require a source-methodology check before attributing the changes to specific policies or events.",'SmallCustom')
page()

# 6 task 1 details
title('05  /  Task 1: collection pipeline')
para('A lightweight Python collector targets the public HTML country-series pages for <b>IT.NET.USER.ZS</b>. It uses <b>Requests + BeautifulSoup</b> to read each country table and export year, country, value and source URL. Tasks 2 and 3 use a separately verified snapshot of the same indicator, creating a coherent research topic without implying a live crawl has already run.')
sub('Implementation')
bullet('Dedicated user agent, mandatory rate-limit delay, robots.txt check, request timeouts and failure handling.')
bullet('Explicit validation of page heading, country, year, duplicate years and a percentage range of 0–100.')
bullet('Source traceability retained in every record; CSV schema is documented for later re-runs.')
bullet('Unit tests check correct parsing and rejection of malformed pages or impossible values.')
sub('Important execution distinction')
para('<b>Completed:</b> collection source code, parser validation, representative HTML fixture tests and the manually verified source-data snapshot. <b>Not completed:</b> an actual live crawler run from this restricted environment. No network-derived crawl row count or successful site-access claim is fabricated.')
para('Command to run in a local environment with Internet access:<br/><font name="Courier">python src/01_scrape_indicator.py --delay 1.5</font>')
sub('Validation and reproducibility')
para('Reproduce the validated analysis with <font name="Courier">python src/02_eda.py</font>, generate the figures and dashboard with <font name="Courier">python src/03_visualize.py</font>, and run the tests with <font name="Courier">python -m unittest discover -s tests -v</font>. A checked-in data snapshot allows Task 2 and Task 3 to be reproduced offline.')
fig('05_distribution.png','Figure 5 — Cross-country distribution across the six common reference years.',maxh=73)
page()

# 7 limitations + submission
title('06  /  Limitations, reflection & references')
sub('What the evidence supports')
para('The observed sample shows substantial 2019–2024 expansion in reported internet use, with very different starting conditions, growth magnitudes and occasional unusual changes. The dashboard provides a convenient way to compare these patterns without implying they represent all countries or every person.')
sub('What the evidence does not support')
bullet('Global average adoption, regional population-weighted estimates, or universal country rankings from this convenience sample.')
bullet('Attribution of the reported shifts to any single policy, economic event, or technological change.')
bullet('Claims about Internet speed, availability of broadband, service affordability, or individual digital skills.')
bullet('Interpreting missing 2025 records as zero usage or assuming all countries were measured using identical methods.')
sub('Evidence sources')
para('<b>1.</b> World Bank World Development Indicators: Individuals using the Internet (% of population), indicator IT.NET.USER.ZS. https://data.worldbank.org/indicator/IT.NET.USER.ZS','SmallCustom')
para('<b>2.</b> International Telecommunication Union (ITU): World Telecommunication/ICT Indicators Database. https://datahub.itu.int/','SmallCustom')
para('<b>3.</b> Country source pages used for the archived 2019–2024 observations: https://api.agentdatahub.de/datasets/wb.IT.NET.USER.ZS (country suffixes IN, US, CN, BR, ID, ZA, GB, DE, JP, MX, BD, VN, KR, CA, AU, FR, TR). Each row of the CSV retains the corresponding source URL. Checked 3 December 2026.','SmallCustom')
para('<b>4.</b> World Bank Data Terms of Use / licensing: https://www.worldbank.org/en/about/legal/terms-of-use-for-datasets','SmallCustom')
sub('Project submission checklist')
para('1. Review the data, code, visuals and explanation and reproduce the commands.<br/>2. Attempt the optional live HTML crawl on a networked computer, respecting the site robots policy.<br/>3. Upload the complete project to a public GitHub repository named <b>codealpha_tasks</b>.<br/>4. A LinkedIn demonstration video tagging CodeAlpha is <b>optional</b> under the December form.<br/>5. Submit links for the completed tasks through the official CodeAlpha form by <b>31 December 2026</b>.','ParaCustom')
para('Internship certificate, recommendation and stipend decisions are determined by CodeAlpha; publication of this report does not guarantee any of them.','SmallCustom')

doc.build(story,onFirstPage=header_footer,onLaterPages=header_footer)
print(f'Generated report: {OUT}')
