# Exercise 4: Cleaning report

## 1. Cleaning plan
| Problem | Task | Priority |
|---|---|---|
| Files contain all years, ages and sexes | Filter to 2025, total, ages 15-29 | 1 |
| Files include non-EU countries and averages | Keep the 27 EU countries | 2 |
| Column names are not clear | Rename them | 3 |
| Data are in three files | Join on the country code | Last |

## 2. Cleaning log
Script: 2-transformations/01_clean.py. The raw files are unchanged.

| Step | What changed | Rows before and after |
|---|---|---|
| 1 | Leaving age: filtered | 2,331 to 27 |
| 2 | Housing cost: filtered | 127,035 to 27 |
| 3 | Unemployment: filtered | 39,153 to 27 |
| 4 | Columns selected and renamed | 27 to 27 |
| 5 | Three tables joined on geo | 27 of 27 countries matched |

## 3. Before and after
| | Before | After |
|---|---|---|
| Files | 3 | 1 (eu27_2025.csv) |
| Missing values | not checked | 0 |

Test: I removed the sex filter on purpose. The leaving age table had 81 rows
instead of 27, because each country has three rows (women, men, total).
The join stopped with an error, so the check in my script works.

## 4. Limits of my data
- The leaving age is an estimate from a survey.
- Break in the series in 2025 (housing): Denmark, Luxembourg, Slovakia.
- Provisional value (housing): Lithuania.
- Different definition (unemployment): Spain, France.
- My own limit: Young people who live with their parents usually don't pay rent, so a low housing burden in Italy doesn't mean that housing is affordable for young people who want to live independently.
