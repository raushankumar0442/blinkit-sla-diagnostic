import sys
sys.path.insert(0, ".")
sys.path.insert(0, "code")

import pandas as pd
from helpers import welch_test
from part_a import build_clean_table, write_results


def summary(df, key):
    """orders, on-time % and mean delivery per value of `key`, worst first."""
    group = df.groupby(key)
    table = pd.DataFrame({"orders": group["on_time"].count(),
                          "on_time_pct": group["on_time"].mean() * 100,
                          "mean_delivery_min": group["delivery_min"].mean()})
    return table.sort_values(by="on_time_pct", ascending=True)


def add_cell(df):
    df["cell"] = df["cluster"] + " | " + df["band"]
    return df


if __name__ == "__main__":
    df, _ = build_clean_table()
    df = add_cell(df)

    tables = {key: summary(df, key) for key in ["cell", "band", "category", "cluster"]}
    tables["cell"] = tables["cell"][tables["cell"]["orders"] >= 150]
    for key, table in tables.items():
        table.to_csv(f"outputs/part_b_{key}_table.csv", index_label=key, float_format="%.4f")

    cells = tables["cell"]
    out = [("cells_with_150_or_more", len(cells))]
    for i in range(3):
        out.append((f"bottleneck_{i+1}", cells.index[i]))
        out.append((f"bottleneck_{i+1}_on_time_pct", float(cells["on_time_pct"].iloc[i])))
    out.append(("fourth_lowest_cell", cells.index[3]))
    out.append(("fourth_lowest_on_time_pct", float(cells["on_time_pct"].iloc[3])))
    for key in ["band", "category", "cluster"]:
        out.append((f"lowest_{key}", tables[key].index[0]))
        out.append((f"lowest_{key}_on_time_pct", float(tables[key]["on_time_pct"].iloc[0])))

    in_neck = df["cell"].map(lambda c: c in list(cells.index[:3]))
    out.append(("bottleneck_orders", int(in_neck.sum())))

    tests = [(df[~in_neck]["delivery_min"], df[in_neck]["delivery_min"]),
             (df[df["cluster"] == "Thane"]["delivery_min"], df[df["cluster"] == "Powai"]["delivery_min"])]
    for n, (a, b) in enumerate(tests, start=1):
        mean_a, mean_b, t, dof, p = welch_test(a, b)
        out += [(f"test{n}_mean_a", float(mean_a)), (f"test{n}_mean_b", float(mean_b)),
                (f"test{n}_t", float(t)), (f"test{n}_df", float(dof)),
                (f"test{n}_p_one_tail", float(p)), (f"test{n}_reject_h0", bool(p < 0.05))]
    write_results("outputs/part_b_results.txt", out)
