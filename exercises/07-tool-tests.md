# Exercise 7: Log of my tests with tools

Before uploading data online: the data are public Eurostat statistics with no personal data, and reuse is allowed.

| Date | Tool (version) | What I tried | Result | Kept or dropped, and why |
|---|---|---|---|---|
| 26 Dec 2026 | Python, matplotlib 3.9.4 | Two scatter plots: leaving age with unemployment and with housing costs | 2-transformations/explore_q1.png | Dropped: good for finding the story and the outlier (Greece), but the country codes overlap and it is not clear for a reader |
| 27 Dec 2026 | Tableau Desktop Public Edition 2026.3 | Map of the leaving age in 27 countries | charts/chart1-map.png | Kept: shows at a glance where people leave early and late |
| 27 Dec 2026 | Tableau Desktop Public Edition 2026.3 | Scatter plot with all labels allowed to overlap | not saved | Dropped: all 27 names were visible, but some covered other dots |
| 27 Dec 2026 | Tableau Desktop Public Edition 2026.3 | Scatter plot of housing costs, Greece and Italy in colour | charts/chart2-housing.png | Kept: the colour leads the eye to the exception |
| 29 Dec 2026 | Tableau Desktop Public Edition 2026.3 | Scatter plot of unemployment | charts/chart3-unemployment.png | Kept: shows honestly that there is no clear link |
| 29 Dec 2026 | Datawrapper (web app, free plan) | Range plot of women and men | charts/chart4-gender-gap.png | Kept: the length of the bar is the gap, which is my question |

## Summary
- Three tools tested: matplotlib, Tableau, Datawrapper.
- Two tools used for the final charts: Tableau and Datawrapper.

## Use of AI
Claude wrote the matplotlib script and suggested the chart types, titles and colours. It guided me step by step, and I built the Tableau and Datawrapper charts myself. This is declared in Appendix A.
