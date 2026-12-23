# Verification log

Claims are taken from Reply 2 of the guided run.

| # | Claim | Checked against (file, value) | Verdict |
|---|---|---|---|
| 1 | On-time rate is 77.9025% on 8,734 clean orders | outputs/part_a_results.txt: on_time_pct = 77.9025, rows_clean = 8734 | supported |
| 2 | Andheri / Evening is worst at 8.2627% | outputs/part_b_results.txt: bottleneck_1_on_time_pct = 8.2627 | supported |
| 3 | Bottleneck means 12.0907 vs 8.1374, reject H0 | outputs/part_b_results.txt: test1_mean_b = 12.0907, test1_mean_a = 8.1374, test1_reject_h0 = yes | supported |
| 4 | Evening rider capacity saves 7,017.7456 minutes | outputs/part_c_results.txt: fix_rank_2_minutes_saved = 7017.7456 | supported as a model estimate |
| 5 | Shorter radius has the highest total, 9,028.5037 minutes | outputs/part_c_results.txt: fix_rank_1 = shorter_radius_0_5km, 9028.5037 | supported |
| 6 | Andheri unexplained residual is 0.9345 minutes | outputs/part_c_results.txt: top_residual_cluster_mean = 0.9345 | supported |

## Defects found
1. Baseline reply: it gives delay figures (gates add 4-8 minutes, rider speed 15-20 km/h, gate fix saves 3-5 minutes) with no source. None is in our data, so they are unsupported.
2. Baseline reply: it states causes (gated societies, traffic, weather, assortment size) as fact. Our data does not measure any of these. Cause unknown.
3. Guided reply: it places the shorter radius third "per guidelines" but gives no business reason, although that fix saves the most minutes.
4. Guided reply: it reports Test 1 without warning that the three cells were picked for looking worst, so the test overstates the evidence. The grounding pack did not include this warning.

## Baseline versus guided
The grounding pack replaced general claims about the industry with our own cells, rates and fix estimates. It also made the assistant state that causes are unknown and that no fix targets Whitefield / Lunch. It did not make the assistant explain its ranking fully or question how Test 1 was set up.
