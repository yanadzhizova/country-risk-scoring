# Building and Testing a Country Risk Score for Anti-Money Laundering

Final project for the **Data Science** course.

When a bank or payment company takes on a customer, it has to check how risky the customer's country is for money laundering. This project combines two independent public data sources into a simple country risk score, explores the data with charts, and tests the score with hypothesis tests against the official FATF grey and black lists.

**Main notebook:** [`country_risk_scoring.ipynb`](country_risk_scoring.ipynb)

## Methods used

| Method | How it is used |
|---|---|
| Working with data | Loading, checking (duplicates, missing and impossible values) and merging two independent sources on country codes |
| Exploratory data analysis and visualisation | Histograms, scatter plots, bar charts; checking that the two sources agree |
| Vectors, matrices, z-scores, dot product | Each country is a vector of 6 indicators; the risk score is **Z · w** |
| Correlation matrix | Do the six indicators tell the same story? |
| Hypothesis testing | Two-sample t-test (FATF-listed vs other countries); Pearson correlation test (risk vs income) |
| Regression (least squares) | Fitting a line and a curve to risk vs income, solved with the normal equations |
| Cosine similarity | Finding countries with similar risk profiles |

## Main results

- The two independent sources agree strongly (correlation −0.88 between the CPI and V-Dem's public-sector corruption).
- Countries on the FATF lists have **significantly higher** risk scores (t-test, p < 0.001).
- Risk is significantly related to income (r ≈ −0.68), but income explains less than half of the differences.

## Data

| Source | Producer | Role |
|---|---|---|
| Corruption Perceptions Index 2024 | Transparency International (via Our World in Data) | Part of the score |
| Governance indicators 2024 | V-Dem Institute (via Our World in Data) | Part of the score |
| Grey and black lists, 30 Oct 2026 | FATF | Testing the score |
| GDP and population | World Bank (via github.com/datasets) | Income analysis |

Links, download dates and notes: [`data/README.md`](data/README.md).

## Project structure

```
country_risk_scoring.ipynb   main notebook (explanations, code and results)
src/
  data_loading.py            loading, checking and joining the data
  risk_scoring.py            z-scores, risk score, correlation matrix, cosine similarity
  linalg_tools.py            least squares: design matrix and normal equations
tests/                       automated checks of the functions (pytest)
data/                        the data files (CSV) and their documentation
```

## How to run

```bash
pip install -r requirements.txt
jupyter notebook country_risk_scoring.ipynb    # then: Kernel -> Restart & Run All
python -m pytest tests                        # optional: run the tests
```

## Use of AI tools

This project was prepared with the help of an AI assistant (Claude, by Anthropic). Details are at the end of the notebook. All data sources are credited.
