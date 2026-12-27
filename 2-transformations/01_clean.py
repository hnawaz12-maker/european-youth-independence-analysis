import pandas as pd

EU27 = ["AT", "BE", "BG", "CY", "CZ", "DE", "DK", "EE", "EL", "ES", "FI", "FR", "HR", "HU",
        "IE", "IT", "LT", "LU", "LV", "MT", "NL", "PL", "PT", "RO", "SE", "SI", "SK"]
YEAR = 2025

# 1. Read the raw files (we never change them)
age = pd.read_csv("1-raw-data/yth_demo_030.csv")
housing = pd.read_csv("1-raw-data/ilc_lvho07a.csv", low_memory=False)
jobs = pd.read_csv("1-raw-data/une_rt_a.csv")
print("Raw rows:", len(age), len(housing), len(jobs))

# 2. Keep only the rows we need
age = age[(age["sex"] == "T") & (age["TIME_PERIOD"] == YEAR) & (age["geo"].isin(EU27))]
housing = housing[(housing["sex"] == "T") & (housing["age"] == "Y15-29")
                  & (housing["rskpovth"] == "TOTAL")
                  & (housing["TIME_PERIOD"] == YEAR) & (housing["geo"].isin(EU27))]
jobs = jobs[(jobs["sex"] == "T") & (jobs["age"] == "Y15-29") & (jobs["unit"] == "PC_ACT")
            & (jobs["TIME_PERIOD"] == YEAR) & (jobs["geo"].isin(EU27))]
print("Clean rows:", len(age), len(housing), len(jobs))

# 3. Keep the useful columns and give them clear names
age = age[["geo", "OBS_VALUE", "OBS_FLAG"]].rename(
    columns={"OBS_VALUE": "leaving_age", "OBS_FLAG": "leaving_age_flag"})
housing = housing[["geo", "OBS_VALUE", "OBS_FLAG"]].rename(
    columns={"OBS_VALUE": "housing_burden_pct", "OBS_FLAG": "housing_flag"})
jobs = jobs[["geo", "OBS_VALUE", "OBS_FLAG"]].rename(
    columns={"OBS_VALUE": "unemployment_pct", "OBS_FLAG": "unemployment_flag"})

# 4. Join the three tables on the country code
merged = age.merge(housing, on="geo", validate="one_to_one")
merged = merged.merge(jobs, on="geo", validate="one_to_one")

# 5. Check the result
print("Merged rows:", len(merged))
print("Missing values:", merged[["leaving_age", "housing_burden_pct", "unemployment_pct"]].isna().sum().sum())
print(merged[merged["geo"] == "IT"].to_string(index=False))

# 6. Save
merged.to_csv("2-transformations/eu27_2025.csv", index=False)
print("Saved")