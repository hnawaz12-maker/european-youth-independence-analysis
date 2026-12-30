import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("2-transformations/eu27_2025.csv")

# Q2: who leaves earliest and latest?
ranked = data.sort_values("leaving_age")[["geo", "leaving_age"]]
print("EARLIEST"); print(ranked.head(5).to_string(index=False))
print("LATEST"); print(ranked.tail(5).to_string(index=False))

# Q1: do the numbers move together? (-1 to +1, 0 = no link)
print("Link with unemployment:", round(data["leaving_age"].corr(data["unemployment_pct"]), 2))
print("Link with housing cost:", round(data["leaving_age"].corr(data["housing_burden_pct"]), 2))

no_greece = data[data["geo"] != "EL"]
print("Housing cost without Greece:", round(no_greece["leaving_age"].corr(no_greece["housing_burden_pct"]), 2))
# Q3: the gap between men and women
raw = pd.read_csv("1-raw-data/yth_demo_030.csv")
raw = raw[(raw["TIME_PERIOD"] == 2025) & (raw["geo"].isin(data["geo"]))]
gap = raw.pivot(index="geo", columns="sex", values="OBS_VALUE").reset_index()
gap["gap"] = (gap["M"] - gap["F"]).round(1)
gap = gap.sort_values("gap", ascending=False)
print("BIGGEST GAP"); print(gap[["geo", "F", "M", "gap"]].head(5).to_string(index=False))
print("SMALLEST GAP"); print(gap[["geo", "F", "M", "gap"]].tail(3).to_string(index=False))
gap.to_csv("2-transformations/gender_gap_2025.csv", index=False)

# Two quick charts for Q1
fig, axes = plt.subplots(1, 2, figsize=(12, 5), sharey=True)
for ax, col in zip(axes, ["unemployment_pct", "housing_burden_pct"]):
    ax.scatter(data[col], data["leaving_age"])
    for _, r in data.iterrows():
        ax.annotate(r["geo"], (r[col], r["leaving_age"]), xytext=(4, 3), textcoords="offset points", fontsize=8)
    ax.set_xlabel(col)
axes[0].set_ylabel("leaving_age")
plt.tight_layout()
plt.savefig("2-transformations/explore_q1.png", dpi=150)
print("Saved")