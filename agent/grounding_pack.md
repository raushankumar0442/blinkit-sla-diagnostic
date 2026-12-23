# Grounding pack

## Facts

| # | Fact | Value | Source file |
|---|---|---|---|
| 1 | Clean orders | 8734 | outputs/part_a_results.txt |
| 2 | On-time rate (<= 10 min) | 77.9025% | outputs/part_a_results.txt |
| 3 | Strict on-time rate (< 10 min) | 65.0905% | outputs/part_a_results.txt |
| 4 | Worst cell: Andheri / Evening | 8.2627% on time | outputs/part_b_results.txt |
| 5 | Second worst: Koramangala / Evening | 30.5785% on time | outputs/part_b_results.txt |
| 6 | Third worst: Whitefield / Lunch | 51.4986% on time | outputs/part_b_results.txt |
| 7 | Test 1, bottlenecks slower than the rest | means 12.0907 vs 8.1374, reject H0 | outputs/part_b_results.txt |
| 8 | Test 2, Thane faster than Powai | p = 0.2697, not shown | outputs/part_b_results.txt |
| 9 | Shorter radius (0.5 km) | 9028.5037 minutes saved | outputs/part_c_results.txt |
| 10 | Evening rider capacity | 7017.7456 minutes saved | outputs/part_c_results.txt |
| 11 | Fruits and vegetables picking | 2960.5123 minutes saved | outputs/part_c_results.txt |
| 12 | Model R-squared | 0.6790 | outputs/part_c_results.txt |
| 13 | Andheri mean residual (unexplained) | 0.9345 minutes | outputs/part_c_results.txt |

## Decision guidelines
1. Read the ranking by minutes saved together with which bottleneck each fix targets. Recommended order: evening capacity, fruits and vegetables picking, shorter radius.
2. A difference counts as real only if a stated test gives p < 0.05; failing that does not mean equal.
3. Never recommend a fix on one number alone.
4. Treat model coefficients as associations and propose an A/B test before a full rollout.
5. Flag that none of the three fixes is aimed at Whitefield lunch.
