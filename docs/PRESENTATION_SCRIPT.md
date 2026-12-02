# LinkedIn project walkthrough (1:45–2:15)

**CodeAlpha Data Analytics Internship — Inderjeet Singh Maan**

**Before filming:** Run the analysis and chart scripts on your own computer, read the report, and make sure you can explain the difference between percentage points and percentage growth. Do **not** say that you personally executed a complete live scrape unless you really ran the scraper successfully.

**0:00–0:20 — Introduction**

"Hello, I'm Inderjeet Singh Maan. This is my CodeAlpha Data Analytics project. I investigated how internet use changed between 2019 and 2024 in 17 selected countries, with a particular interest in India's growth. I chose a recent published indicator rather than an outdated demonstration dataset."

**0:20–0:45 — Source and collection method**

"The data comes from the International Telecommunication Union through World Bank WDI. I checked 17 country-series pages and saved a documented snapshot with each source URL. I also implemented a Python HTML collector using Requests and BeautifulSoup, including page validation and rate limits. The parser tests pass. [If live scrape was actually completed, show the command/output and state your result.]"

**0:45–1:20 — Analysis**

"I cleaned and checked 102 country-year observations, verified the annual coverage and looked for duplicate and missing values. India went from about 29.5 percent in 2019 to about 64.9 percent in 2024. That's 35.4 percentage points, not 35.4 percent relative growth. I also noticed that some countries have unusual jumps or declines, which should not be explained without checking how the source data was collected."

**1:20–1:50 — Visualization**

"These charts compare individual country trajectories, the size of changes, starting levels, and the distribution of observations. The offline HTML dashboard supports hover details and country selection. I intentionally ended the common-year comparison in 2024 because 2025 data isn't available for every selected country."

**1:50–2:05 — Reflection**

"My biggest learning is that good analysis begins with defining a fair comparison. Verifying dates, measurements and missing values matters as much as making an attractive chart. The dataset, reproducible code, tests, documentation and report are in my GitHub repository."

**Caption (paste your real link before posting):**

> During my CodeAlpha Data Analytics internship, I analyzed 2019–2024 internet-use observations for 17 selected countries using an ITU indicator published by World Bank WDI. I built a reproducible Python EDA workflow, validated 102 observations, created five charts and an offline dashboard, and documented the source and limitations. This is a selected-country study, not a population-weighted global estimate.  
>  
> GitHub: [PASTE THE ACTUAL URL HERE]  
> #CodeAlpha #DataAnalytics #Python #WebScraping #EDA #DataVisualization
