# Assigned Task 3 — Data Visualization (Completed)

This task presents recent internet-adoption statistics in five static figures plus a self-contained interactive dashboard.

![Country comparison](../assets/02_country_change.png)

## Deliverables

- [Plot generation script](../src/03_visualize.py)
- [Interactive dashboard (download/open as HTML)](../outputs/interactive_dashboard.html)
- [Country trajectories](../assets/01_country_trajectories.png)
- [Country growth ranking](../assets/02_country_change.png)
- [2019 vs 2024 comparison](../assets/03_dumbbell_comparison.png)
- [Starting penetration vs change](../assets/04_baseline_vs_change.png)
- [Country-level distributions](../assets/05_distribution.png)
- [Technical PDF report](../CodeAlpha_Analytics_Submission_Report.pdf)

## Reproduce

From the repo root:

```bash
pip install -r requirements.txt
python src/02_eda.py
python src/03_visualize.py
```

Open `outputs/interactive_dashboard.html` in a browser. It works offline, with no external chart libraries.

Charts and summaries display an **unweighted selected-country sample**, not global population-wide estimates.
