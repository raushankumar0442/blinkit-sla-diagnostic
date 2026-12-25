# Blinkit Delivery SLA Diagnostic

## Project Overview
Blinkit promises delivery in 10 minutes, but a city-wide average does not show where that promise breaks. This project studies orders from Mumbai and Bengaluru. The objective is to find the weakest areas and time bands, test whether the gaps are real, and prioritise three operational fixes.

## Business Questions
1. Can the order data be trusted?
2. Where exactly does the 10-minute promise break, and is the gap real?
3. Which three fixes should come first, and how many minutes could each save?

## Dataset Overview
- **File:** `orders_raw.csv`, created by `generate_data.py`
- **Raw size:** 9060 rows and 10 columns
- **Clean size:** 8734 orders
- **Time period:** 4 weeks (28 order dates)
- **Coverage:** Mumbai and Bengaluru, 6 store clusters, 5 product categories
- **Columns:** order_id, store_id, cluster, city, category, order_ts, items, distance_km, riders_per_open_order, delivery_min
- **On-time rule:** delivery_min <= 10

**Disclaimer:** The data is synthetic. It does not contain real Blinkit company or customer data.

## Tools and Technologies
- Python 3.12 or newer
- pandas 3.0.6, numpy 2.5.4, scipy 1.18.1
- GitHub for submission
- Gemini for the Part D AI runs

## Methodology
1. **Data cleaning:** remove duplicates, count defects, standardise names, replace impossible values with medians, drop blank delivery times and create new columns.
2. **Exploratory data analysis (EDA):** compare on-time rate by cluster and time band, band, category and cluster.
3. **Hypothesis testing:** two one-tailed Welch t-tests at alpha 0.05.
4. **Regression analysis:** check correlations, then model delivery time using items, distance, evening peak and fruits and vegetables.
5. **Sizing:** estimate the minutes saved by each of three fixes.

### Cleaning rules and why
1. Exact duplicates are dropped because a repeated row would count one order twice.
2. Defects are counted before changes so the scale of each problem is on record.
3. Cluster and category text is standardised so one place or product is not split into several groups.
4. Impossible values are replaced by the median of valid values because the order is real and the median resists extremes.
5. Blank delivery times are dropped, not filled, because a filled value would invent the outcome being measured.
6. Derived columns are built last so they use only cleaned values.

Both medians (delivery 9.0 min, distance 1.8 km) were computed on the de-duplicated table before any value was replaced.

## Key Findings and Recommendations

### Findings
- Overall on-time rate is 77.9025% (65.0905% if the rule is under 10 minutes).
- Worst cells: Andheri Evening (8.2627%), Koramangala Evening (30.5785%) and Whitefield Lunch (51.4986%).
- Bottleneck cells average 12.0907 minutes against 8.1374 for other orders. The difference is statistically significant.
- A difference between Thane and Powai is not shown (p = 0.2697).
- The regression model has an R-squared of 0.6790.

### Recommendations in priority order
| Priority | Fix | Estimated minutes saved |
|---|---|---|
| 1 | Add evening-peak rider capacity | 7017.7456 |
| 2 | Speed up fruits and vegetables picking | 2960.5123 |
| 3 | Cut delivery distance by 0.5 km | 9028.5037 |

The distance fix saves the most minutes, but it is ranked third because it does not target a specific bottleneck.

## Project Structure
| Folder or file | Purpose |
|---|---|
| `code/` | Scripts for Part A (cleaning), Part B (diagnosis) and Part C (regression and sizing) |
| `outputs/` | Fingerprint, results files and CSV tables |
| `docs/` | KPI tree, data dictionary, findings, chart specification and executive memo |
| `agent/` | Agent specification, grounding pack, two AI runs and verification log |
| `generate_data.py` | Creates the synthetic dataset |
| `helpers.py` | Helper functions provided with the brief |
| `requirements.txt` | Python packages and versions |

## Installation and Execution

**Prerequisites:** Python 3.12 or newer and pip.

Download or clone this repository, open a terminal in its root folder, and run:

```
pip install -r requirements.txt
python3 generate_data.py
python3 code/part_a.py
python3 code/part_b.py
python3 code/part_c.py
```

On Windows, use `python` instead of `python3`.

### Fingerprint
```
orders_raw.csv rows = 9060
sum of items = 37016
sum of store_id = 59229
```

## Limitations
- The data is synthetic, so the findings do not describe real Blinkit operations.
- It covers only four weeks and two cities.
- Correlation does not necessarily imply causation. The causes of the bottlenecks are unknown.
- Riders per open order and evening peak are highly correlated (-0.9607), so riders was left out of the final model.
- Minutes saved are estimates and should be checked with an A/B test.
- The three worst cells were selected before testing, so the t-test overstates the evidence.
- None of the three fixes directly targets Whitefield Lunch.
- Cost data is not available.


## AI help
AI tools (Claude and Gemini) were used only as supporting tools during the development of this project. I independently worked on the project and used Claude for guidance and assistance only when I encountered difficulties or needed help understanding or resolving specific issues. Gemini was used to support the Part D runs. The project work, decisions, review, and final verification were carried out by me.
