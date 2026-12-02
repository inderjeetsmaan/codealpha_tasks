# Assigned Task 2 — Exploratory Data Analysis (Completed)

I examined the World Bank/ITU internet-use indicator in **17 selected countries, 2019–2024**.

## What was analyzed?

- Country-year coverage, columns, data types and missing values
- Duplicate keys and valid percentage range (0–100)
- Annual unweighted mean and median across the selected countries
- Country-level 2019-to-2024 changes (in percentage points)
- Starting penetration against subsequent change
- Non-monotonic series and changes warranting source-methodology review

## Deliverables

- [Data-cleaning and EDA source](../src/02_eda.py)
- [Full analysis notebook](../CodeAlpha_Internet_Adoption_Analysis.ipynb)
- [Source CSV](../data/internet_users_2019_2024.csv)
- [Statistics output](../outputs/analysis_summary.json)
- [Country changes](../outputs/country_changes_2019_2024.csv)
- [Yearly summary](../outputs/yearly_sample_statistics.csv)
- [Quality-control tests](../tests/test_analysis.py)
- [Report](../CodeAlpha_Analytics_Submission_Report.pdf)

## Reproduce

From the repo root:

```bash
pip install -r requirements.txt
python src/02_eda.py
python -m unittest discover -s tests -v
```

**Interpretation:** The country set is a convenience sample, not a world estimate. Percentage-point changes are different from relative percentage growth.
