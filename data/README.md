# Data sources

All files in this folder are snapshots, so that the notebook gives the same results every time it runs. They were downloaded in **December 2026**.

## 1. `cpi_2024.csv` — Corruption Perceptions Index 2024

- **Producer:** Transparency International, https://www.transparency.org/en/cpi/2024
- **Downloaded from:** Our World in Data, https://ourworldindata.org/grapher/ti-corruption-perception-index (CSV download)
- **Scale:** 0 (highly corrupt) to 100 (very clean)
- **Processing:** only the year 2024 was kept. Columns: `iso_code`, `year`, `cpi_score`. Our World in Data uses the code `OWID_KOS` for Kosovo, which has no ISO code.

## 2. `vdem_2024.csv` — V-Dem governance indicators 2024

- **Producer:** V-Dem Institute, University of Gothenburg, https://www.v-dem.net
- **Downloaded from:** Our World in Data (CSV downloads):
  - https://ourworldindata.org/grapher/public-sector-corruption-index
  - https://ourworldindata.org/grapher/executive-corruption-index
  - https://ourworldindata.org/grapher/rule-of-law-index
  - https://ourworldindata.org/grapher/judicial-constraints-on-the-executive-index
  - https://ourworldindata.org/grapher/freedom-of-expression-index
- **Scale:** 0 to 1. For the two corruption indicators higher means *more* corrupt; for the other three higher means *better*.
- **Processing:** only the year 2024 and only countries with an ISO code were kept; the five indicators were joined into one table by country code; values were rounded to 4 decimal places.

**Check:** after saving, the number of countries and the sum of every column were compared with the original downloads, and all matched.

## 3. `fatf_lists_2026-10-30.csv` — FATF grey and black lists

- **Producer:** Financial Action Task Force (FATF)
- **Sources:**
  - Jurisdictions under Increased Monitoring – 30 October 2026: https://www.fatf-gafi.org/en/publications/High-risk-and-other-monitored-jurisdictions/increased-monitoring-october-2026.html
  - High-Risk Jurisdictions subject to a Call for Action – 30 October 2026: https://www.fatf-gafi.org/en/publications/High-risk-and-other-monitored-jurisdictions/call-for-action-october-2026.html
- **Processing:** typed in by hand from the two public statements, with ISO codes added (21 jurisdictions: 18 grey, 3 black). At this plenary Bulgaria, Côte d'Ivoire, the Democratic Republic of the Congo and Monaco were removed from the grey list.
- **Use:** validation only. The lists are **not** used to build the score.

## 4. `gdp.csv` and `population.csv` — World Bank

- **Producer:** World Bank (World Development Indicators: GDP in current US$, total population)
- **Downloaded from:** https://github.com/datasets/gdp and https://github.com/datasets/population (`data/gdp.csv`, `data/population.csv`), unchanged
- **Use:** GDP per person, for the least-squares analysis in section 8, and country names.
