# Blinkit Delivery SLA Diagnostic

## Run order (from the repository root)

    pip install -r requirements.txt
    python3 generate_data.py
    python3 code/part_a.py
    python3 code/part_b.py
    python3 code/part_c.py

## Fingerprint

    orders_raw.csv rows = 9060
    sum of items = 37016
    sum of store_id = 59229

## Cleaning rules and why
1. Exact duplicates are dropped because a repeated row would count one order twice.
2. Defects are counted before changes so the scale of each problem is on record.
3. Cluster and category text is standardised so one place or product is not split into several groups.
4. Impossible values are replaced by the median of valid values because the order is real and the median resists extremes.
5. Blank delivery times are dropped, not filled, because a filled value would invent the outcome being measured.
6. Derived columns are built last so they use only cleaned values.

Both medians (delivery 9.0 min, distance 1.8 km) were computed on the de-duplicated table before any value was replaced.


## AI help
AI tools (Claude and Gemini) were used only as supporting tools during the development of this project. I independently worked on the project and used Claude for guidance and assistance only when I encountered difficulties or needed help understanding or resolving specific issues. Gemini was used to support the Part D runs. The project work, decisions, review, and final verification were carried out by me.
