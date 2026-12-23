import sys
sys.path.insert(0, ".")
sys.path.insert(0, "code")

import pandas as pd
from helpers import ols_report
from part_a import build_clean_table, write_results

ALL_PREDICTORS = ["items", "distance_km", "evening_peak", "fruits_veg", "riders_per_open_order"]
FINAL_PREDICTORS = ["items", "distance_km", "evening_peak", "fruits_veg"]

if __name__ == "__main__":
    df, facts = build_clean_table()

    corr = df[ALL_PREDICTORS].corr()
    full, full_r2, _ = ols_report(df[ALL_PREDICTORS], df["delivery_min"])
    model, r2, n = ols_report(df[FINAL_PREDICTORS], df["delivery_min"])
    model.to_csv("outputs/part_c_regression.csv", index_label="term", float_format="%.4f")

    def predict(row):
        value = model.loc["intercept", "coef"]
        for term in FINAL_PREDICTORS:
            value += model.loc[term, "coef"] * row[term]
        return value

    df["residual"] = df["delivery_min"] - df.apply(predict, axis=1)
    residuals = pd.DataFrame({"residual": df.groupby("cluster")["residual"].mean()})
    residuals = residuals.sort_values(by="residual", ascending=False)
    residuals.to_csv("outputs/part_c_residual_by_cluster.csv", index_label="cluster", float_format="%.4f")

    coef = model["coef"]
    fixes = pd.DataFrame({"minutes": {
        "evening_peak_capacity": coef["evening_peak"] * facts["evening_peak_orders"],
        "fruits_veg_picking": coef["fruits_veg"] * facts["fruits_veg_orders"],
        "shorter_radius_0_5km": coef["distance_km"] * 0.5 * n,
    }}).sort_values(by="minutes", ascending=False)

    out = [("corr_riders_evening_peak", float(corr.loc["riders_per_open_order", "evening_peak"])),
           ("corr_items_distance", float(corr.loc["items", "distance_km"])),
           ("full_model_r2", float(full_r2)),
           ("full_model_coef_evening_peak", float(full.loc["evening_peak", "coef"])),
           ("full_model_coef_riders", float(full.loc["riders_per_open_order", "coef"])),
           ("model_n", int(n)),
           ("model_r2", float(r2))]
    for term in ["intercept"] + FINAL_PREDICTORS:
        out.append((f"coef_{term}", float(model.loc[term, "coef"])))
        out.append((f"p_{term}", float(model.loc[term, "p_value"])))
    for rank in range(3):
        out.append((f"fix_rank_{rank+1}", fixes.index[rank]))
        out.append((f"fix_rank_{rank+1}_minutes_saved", float(fixes["minutes"].iloc[rank])))
    flagged = sorted(residuals[residuals["residual"] > 0.5].index)
    out.append(("clusters_flagged_residual_gt_0_5", "; ".join(flagged) if flagged else "none"))
    out.append(("top_residual_cluster", residuals.index[0]))
    out.append(("top_residual_cluster_mean", float(residuals["residual"].iloc[0])))
    write_results("outputs/part_c_results.txt", out)
