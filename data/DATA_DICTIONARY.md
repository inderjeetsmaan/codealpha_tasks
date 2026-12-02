# Data dictionary / provenance

**Indicator:** `IT.NET.USER.ZS` — Individuals using the Internet (% of population). Internet use means an individual accessed the Internet within the prior three months; it does not measure internet quality or subscription counts.

**Original statistical producer:** International Telecommunication Union (ITU); **publisher:** World Bank, World Development Indicators (WDI). **Snapshot:** country series shown by Agent Data Hub, checked 3 December 2026. See per-row `source_page` links. Original World Bank indicator: https://data.worldbank.org/indicator/IT.NET.USER.ZS . License: World Bank Open Data CC BY 4.0; attribution required.

**Scope:** Intentional, non-random set of 17 countries, chosen for geographic and economic diversity. 2019 to 2024 inclusive: six annual observations per country, all verified in source tables. **Not a representative global sample.** Country values are not weighted by population. Country-group labels are for convenient comparison, not official World Bank regional definitions.

**Fields:**
- `country_code`: two-letter series code used by source pages (e.g., IN, US)
- `country`: display name
- `comparison_group`: editorial grouping for dashboard, not an official region series
- `year`: annual reference year (2019–2024)
- `internet_users_pct`: population share in percent, 0–100; *percentage-point changes* used for differences
- `source_page`: publicly accessible snapshot and historical values for that country

**Collection method:** The enclosed CSV was carefully transcribed from the public source tables and checked using the pipeline. **It is not represented as the result of running the automated HTML scraper.** `src/01_scrape_indicator.py` offers a reproducible polite scraper; network execution was not available in the build environment. This distinction is disclosed in the report.

**Missing values and 2025:** No missing observations within the selected 17×6 2019–2024 panel. 2025 is available in a subset, saved separately; *do not* merge it into the complete panel or treat absent 2025 figures as zero.

**Interpretation:** Annual series are subject to new estimates, survey design differences and later revisions. Some changes (especially China 2022→2023 and Japan over the period) merit methodology checks before being interpreted as exact behavioral shifts. No causal claims and no country-population weighting.
