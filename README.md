# Young Europeans leave home earlier where housing costs weigh more, except in Greece

Project work for Data Visualization 2026/27, University of Milano-Bicocca.
Author: Hamza Nawaz

## Question

Did young people leave home later in EU countries with higher youth unemployment or higher housing costs in 2025?

**Short answer:** no. Youth unemployment shows no clear link with the leaving age (correlation 0.02). Where housing costs weigh more, young people tend to leave earlier (-0.34, or -0.69 without Greece). This is a link between countries, not a cause.

## What is in each folder

| Folder | What it contains |
|---|---|
| `1-raw-data` | The three original Eurostat files, not changed |
| `2-transformations` | The Python scripts and the cleaned tables |
| `3-chart-data` | The data of each chart |
| `4-method` | My questions and the licence check |
| `charts` | The four final charts and the Tableau workbook |
| `exercises` | Exercises 1, 4, 7 and 11 |
| `ai-conversations` | My conversation with the AI |

## Data

All data come from Eurostat and cover the 27 EU countries in 2025.

| File | What it measures |
|---|---|
| [yth_demo_030](https://ec.europa.eu/eurostat/databrowser/view/yth_demo_030/default/table) | Average age of leaving the parental home |
| [ilc_lvho07a](https://ec.europa.eu/eurostat/databrowser/view/ilc_lvho07a/default/table) | Housing cost overburden rate, ages 15-29 |
| [une_rt_a](https://ec.europa.eu/eurostat/databrowser/view/une_rt_a/default/table) | Unemployment rate, ages 15-29 |

I filtered, joined and renamed the data. Eurostat is not responsible for these changes.

## How to repeat the work

You need Python 3 with pandas and matplotlib. Run the scripts from the main folder, in this order:

```bash
pip install pandas matplotlib
python3 2-transformations/01_clean.py
python3 2-transformations/02_explore.py
python3 2-transformations/03_chart_data.py
```

1. `01_clean.py` filters the raw data and joins the three tables.
2. `02_explore.py` calculates the rankings and correlations.
3. `03_chart_data.py` saves one file for each chart.

I made Charts 1 to 3 with Tableau Desktop Public Edition 2026.3, and Chart 4 with Datawrapper.

## Use of AI

I used Claude to learn the steps, write the Python code and write the texts, and ChatGPT to check the slides. The full list is in Appendix A of my project PDF.

- Claude: [ai-conversations/claude-conversation.pdf](ai-conversations/claude-conversation.pdf)
- ChatGPT: [shared conversation](https://chatgpt.com/share/6b345db4-ca30-83ec-ac7f-1f16b0909ce1)

## Licence

- **My work:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
- **Data:** Eurostat, reuse authorised if the source is acknowledged. See `4-method/eurostat-licence.txt`.
- **Base map of Chart 1:** © Mapbox © OpenStreetMap, with their own terms.
