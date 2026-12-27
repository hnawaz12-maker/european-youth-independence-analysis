import pandas as pd

NAMES = {"AT": "Austria", "BE": "Belgium", "BG": "Bulgaria", "CY": "Cyprus", "CZ": "Czechia",
         "DE": "Germany", "DK": "Denmark", "EE": "Estonia", "EL": "Greece", "ES": "Spain",
         "FI": "Finland", "FR": "France", "HR": "Croatia", "HU": "Hungary", "IE": "Ireland",
         "IT": "Italy", "LT": "Lithuania", "LU": "Luxembourg", "LV": "Latvia", "MT": "Malta",
         "NL": "Netherlands", "PL": "Poland", "PT": "Portugal", "RO": "Romania", "SE": "Sweden",
         "SI": "Slovenia", "SK": "Slovakia"}

data = pd.read_csv("2-transformations/eu27_2025.csv")
data.insert(1, "country", data["geo"].map(NAMES))
data[["geo", "country", "leaving_age"]].to_csv("3-chart-data/chart1_leaving_age.csv", index=False)
data[["geo", "country", "leaving_age", "housing_burden_pct"]].to_csv("3-chart-data/chart2_housing.csv", index=False)
data[["geo", "country", "leaving_age", "unemployment_pct"]].to_csv("3-chart-data/chart3_unemployment.csv", index=False)

gap = pd.read_csv("2-transformations/gender_gap_2025.csv")
gap.insert(1, "country", gap["geo"].map(NAMES))
gap = gap.rename(columns={"F": "women", "M": "men", "gap": "gap_years"})
gap[["geo", "country", "women", "men", "gap_years"]].to_csv("3-chart-data/chart4_gender_gap.csv", index=False)

print("Countries without a name:", data["country"].isna().sum() + gap["country"].isna().sum())
print("Rows:", len(data), len(gap))
print("Saved 4 files")