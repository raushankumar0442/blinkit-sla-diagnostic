import sys
sys.path.insert(0, ".")
import os

import pandas as pd
from helpers import load_csv, drop_exact_duplicates, count_distinct, fmt

CLUSTERS = {"andheri": "Andheri", "andheri w": "Andheri", "powai": "Powai", "thane": "Thane",
            "koramangala": "Koramangala", "kormangala": "Koramangala",
            "whitefield": "Whitefield", "white field": "Whitefield",
            "hsr": "HSR Layout", "hsr layout": "HSR Layout"}


def fix_cluster(text):
    return CLUSTERS[text.strip().lower()]


def fix_category(text):
    return text.strip().lower().replace("and", "&").title()


def band_of(hour):
    if 6 <= hour <= 10:
        return "Morning"
    if 11 <= hour <= 14:
        return "Lunch"
    if 15 <= hour <= 18:
        return "Afternoon"
    return "Evening"


def hour_of(ts):
    return int(ts[11:13])


def build_clean_table():
    """Apply the pinned cleaning rules in order. Returns (clean table, facts)."""
    facts = {}
    raw = load_csv("data/orders_raw.csv")

    # 1. Exact duplicates
    df = drop_exact_duplicates(raw).copy()
    facts["raw_rows"] = len(raw)
    facts["duplicate_rows"] = len(raw) - len(df)
    facts["rows_after_dedupe"] = len(df)

    # 2. Count defects before changing anything
    facts["blank_delivery_min"] = int(df["delivery_min"].isna().sum())
    facts["impossible_delivery"] = int((df["delivery_min"] > 90).sum())
    facts["impossible_distance"] = int((df["distance_km"] > 10).sum())
    facts["distinct_cluster_spellings_before"] = count_distinct(df["cluster"])
    facts["distinct_category_spellings_before"] = count_distinct(df["category"])

    # 3. Standardise text
    df["cluster"] = df["cluster"].map(fix_cluster)
    df["category"] = df["category"].map(fix_category)
    facts["distinct_cluster_after"] = count_distinct(df["cluster"])
    facts["distinct_category_after"] = count_distinct(df["category"])

    # 4. Impossible values: compute both medians BEFORE replacing anything
    median_delivery = df[df["delivery_min"] <= 90]["delivery_min"].median()
    median_distance = df[df["distance_km"] <= 10]["distance_km"].median()
    df.loc[df["delivery_min"] > 90, "delivery_min"] = median_delivery
    df.loc[df["distance_km"] > 10, "distance_km"] = median_distance
    facts["median_valid_delivery"] = float(median_delivery)
    facts["median_valid_distance"] = float(median_distance)

    # 5. Blank delivery times
    df = df.dropna().copy()
    facts["rows_clean"] = len(df)

    # 6. Derived columns
    df["order_date"] = pd.to_datetime(df["order_ts"]).dt.normalize()
    df["order_hour"] = df["order_ts"].map(hour_of)
    df["band"] = df["order_hour"].map(band_of)
    df["on_time"] = (df["delivery_min"] <= 10).astype(int)
    df["on_time_strict"] = (df["delivery_min"] < 10).astype(int)
    df["fruits_veg"] = (df["category"] == "Fruits & Vegetables").astype(int)
    df["evening_peak"] = (df["band"] == "Evening").astype(int)

    facts["distinct_order_dates"] = count_distinct(df["order_date"])
    facts["orders_mumbai"] = int((df["city"] == "Mumbai").sum())
    facts["orders_bengaluru"] = int((df["city"] == "Bengaluru").sum())
    facts["on_time_pct"] = float(df["on_time"].mean() * 100)
    facts["on_time_pct_strict"] = float(df["on_time_strict"].mean() * 100)
    facts["mean_delivery_min"] = float(df["delivery_min"].mean())
    facts["median_delivery_min"] = float(df["delivery_min"].median())
    facts["fruits_veg_orders"] = int(df["fruits_veg"].sum())
    facts["evening_peak_orders"] = int(df["evening_peak"].sum())
    return df, facts


def write_results(path, pairs):
    os.makedirs("outputs", exist_ok=True)
    with open(path, "w") as f:
        for key, value in pairs:
            f.write(f"{key} = {fmt(value)}\n")


if __name__ == "__main__":
    df, facts = build_clean_table()
    write_results("outputs/part_a_results.txt", facts.items())

    raw = load_csv("data/orders_raw.csv")
    with open("outputs/fingerprint.txt", "w") as f:
        f.write(f"orders_raw.csv rows = {len(raw)}\n")
        f.write(f"sum of items = {int(raw['items'].sum())}\n")
        f.write(f"sum of store_id = {int(raw['store_id'].sum())}\n")
