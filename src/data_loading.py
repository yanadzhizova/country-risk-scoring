"""Loading, checking and merging the data sources used in the project.

Sources (details and licences in data/README.md):
  1. Transparency International - Corruption Perceptions Index (CPI) 2024
  2. V-Dem Institute - governance indicators 2024
  3. FATF - grey and black lists, 30 October 2026 (used only for validation)
  4. World Bank - GDP and population (used for the income analysis)
"""

from pathlib import Path

import pandas as pd

DATA_DIR = Path(__file__).resolve().parent.parent / "data"

VDEM_COLUMNS = [
    "public_sector_corruption",
    "executive_corruption",
    "rule_of_law",
    "judicial_constraints",
    "freedom_of_expression",
]

# Valid range of every indicator, used to check the raw files.
EXPECTED_RANGES = {"cpi_score": (0, 100), **{column: (0, 1) for column in VDEM_COLUMNS}}


def load_cpi(path: Path = DATA_DIR / "cpi_2024.csv") -> pd.DataFrame:
    """Load the CPI scores (0 = highly corrupt, 100 = very clean)."""
    return pd.read_csv(path)


def load_vdem(path: Path = DATA_DIR / "vdem_2024.csv") -> pd.DataFrame:
    """Load the five V-Dem indicators (all on a 0 to 1 scale)."""
    return pd.read_csv(path)


def load_fatf(path: Path = DATA_DIR / "fatf_lists_2026-10-30.csv") -> pd.DataFrame:
    """Load the FATF grey and black lists."""
    return pd.read_csv(path)


def load_gdp_per_capita(year: int) -> pd.DataFrame:
    """Compute GDP per person (current US$) from the World Bank GDP and population files."""
    gdp = pd.read_csv(DATA_DIR / "gdp.csv")
    population = pd.read_csv(DATA_DIR / "population.csv")
    gdp = gdp[gdp["Year"] == year][["Country Name", "Country Code", "Value"]]
    population = population[population["Year"] == year][["Country Code", "Value"]]
    merged = gdp.merge(population, on="Country Code", suffixes=("_gdp", "_population"))
    merged["gdp_per_capita"] = merged["Value_gdp"] / merged["Value_population"]
    return merged.rename(columns={"Country Name": "country", "Country Code": "iso_code"})[
        ["iso_code", "country", "gdp_per_capita"]
    ]


def load_country_names() -> pd.Series:
    """Country names indexed by ISO code, for readable tables and charts.

    World Bank names are used, with a few long official names shortened.
    Taiwan is not covered by the World Bank, so it is added by hand.
    """
    population = pd.read_csv(DATA_DIR / "population.csv")
    names = population.drop_duplicates("Country Code").set_index("Country Code")["Country Name"]
    overrides = {
        "PRK": "North Korea", "KOR": "South Korea", "IRN": "Iran", "VEN": "Venezuela",
        "EGY": "Egypt", "RUS": "Russia", "YEM": "Yemen", "SYR": "Syria", "COD": "DR Congo",
        "COG": "Congo", "GMB": "Gambia", "KGZ": "Kyrgyzstan", "HKG": "Hong Kong",
        "SOM": "Somalia", "LAO": "Laos", "SVK": "Slovakia", "TWN": "Taiwan",
    }
    return pd.concat([names[~names.index.isin(overrides)], pd.Series(overrides)])


def check_table(df: pd.DataFrame, name: str) -> list[str]:
    """Run basic quality checks and return a list of problems (empty if none).

    Checks: duplicate country codes, missing values, and values outside the
    indicator's documented range.
    """
    problems = []
    duplicates = df["iso_code"].duplicated().sum()
    if duplicates:
        problems.append(f"{name}: {duplicates} duplicated country codes")
    missing = int(df.isna().sum().sum())
    if missing:
        problems.append(f"{name}: {missing} missing values")
    for column, (low, high) in EXPECTED_RANGES.items():
        if column in df.columns:
            outside = ((df[column] < low) | (df[column] > high)).sum()
            if outside:
                problems.append(f"{name}: {outside} values of {column} outside [{low}, {high}]")
    return problems


def merge_sources(cpi: pd.DataFrame, vdem: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    """Join CPI and V-Dem on the ISO 3166-1 alpha-3 country code.

    An inner join keeps only countries present in both sources, so every
    country in the result has all six indicators. The report lists the
    countries lost on each side, so that the merge can be checked.
    """
    merged = cpi.merge(vdem, on=["iso_code", "year"], how="inner")
    report = {
        "cpi_countries": len(cpi),
        "vdem_countries": len(vdem),
        "merged_countries": len(merged),
        "only_in_cpi": sorted(set(cpi["iso_code"]) - set(merged["iso_code"])),
        "only_in_vdem": sorted(set(vdem["iso_code"]) - set(merged["iso_code"])),
    }
    return merged, report
