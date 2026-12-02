# CodeAlpha — Data Analytics Internship Projects
**December 2026 | Inderjeet Singh Maan**

This repository contains my work on **recent internet adoption in 17 selected countries, 2019–2024**, using the World Bank `IT.NET.USER.ZS` indicator (original statistical producer: ITU).

![Country-level internet adoption](assets/01_country_trajectories.png)

## Project navigation

| Assigned task | Project folder | Key deliverables | Verification |
|---|---|---|---|
| Task 1 — Web Scraping | [Task 1](task_1_web_scraping/) | Python Requests / BeautifulSoup collector, parser tests | Implemented and parser-tested; live collection pending |
| Task 2 — Exploratory Data Analysis | [Task 2](task_2_exploratory_data_analysis/) | Cleaning and quality checks, 102-observation analysis, notebook | Completed and locally tested |
| Task 3 — Data Visualization | [Task 3](task_3_data_visualization/) | Five figures, an offline HTML dashboard, technical report | Completed and locally tested |

**For the submission form:** At least two completed tasks are required. The two fully reproducible offline deliverables are **Exploratory Data Analysis (assigned Task 2)** and **Data Visualization (assigned Task 3)**. The scraping task must not be described as a completed live crawl unless it has been executed and checked.

## Selected results

- 17 deliberately selected countries, annual observations from 2019–2024, 102 records.
- India: **29.52%** (2019) to **64.94%** (2024), an increase of **35.42 percentage points**.
- Selected-country median (unweighted): **73.98%** (2019) to **87.31%** (2024).
- These sample statistics are **not** population-weighted world estimates.

## Explore the work

- [EDA code](src/02_eda.py) · [Notebook](CodeAlpha_Internet_Adoption_Analysis.ipynb) · [Cleaned data](data/internet_users_2019_2024.csv)
- [Visualization code](src/03_visualize.py) · [Dashboard](outputs/interactive_dashboard.html) · [Figures](assets/)
- [PDF technical report](CodeAlpha_Analytics_Submission_Report.pdf)
- [Data dictionary, source and caveats](data/DATA_DICTIONARY.md)
- [Submission checklist](docs/SUBMISSION_CHECKLIST.md)

## Reproduce the analysis

Python 3.10+:

```bash
pip install -r requirements.txt
python src/02_eda.py
python src/03_visualize.py
python -m unittest discover -s tests -v
```

Optionally rebuild the PDF using `python build_report.py`.

The internet-adoption CSV is a documented, checked snapshot of published values—not a claimed output of the live scraping program. Task 1 contains a separate scraper that respects `robots.txt` and delays requests.

## Data attribution

Indicator: `IT.NET.USER.ZS`, **Individuals using the Internet (% of population)**. Source: International Telecommunication Union (ITU), published in World Bank World Development Indicators. See [World Bank series](https://data.worldbank.org/indicator/IT.NET.USER.ZS) and [source notes](data/DATA_DICTIONARY.md). The set of countries was selected for a comparative educational case study and is not a statistically representative world sample.
