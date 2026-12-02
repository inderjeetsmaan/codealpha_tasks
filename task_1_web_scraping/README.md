# Assigned Task 1 — Web Scraping

**Objective:** Collect publicly published annual internet-use indicator values using Python.

- [Python scraper](../src/01_scrape_indicator.py): `requests`, `BeautifulSoup`, `RobotFileParser`, polite delays
- [Parser tests](../tests/test_scraper.py)
- [Source methodology](../data/DATA_DICTIONARY.md)
- [Research data snapshot](../data/internet_users_2019_2024.csv)

## Verification status

The scraper implementation and parser unit tests are complete. **A live network crawl has not yet succeeded in this working environment.** The research snapshot was checked separately against published indicator tables and must not be represented as live-scraped output.

To attempt the live collection from a networked machine:

```bash
pip install -r requirements.txt
python src/01_scrape_indicator.py --delay 1.5 --output data/internet_users_live_scrape.csv
```

Run from the repository root. The script checks robots.txt and refuses to proceed when disallowed or unavailable. Verify the output against source pages before including this task as a completed live collection.
