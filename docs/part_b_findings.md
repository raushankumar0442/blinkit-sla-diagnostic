# Part B findings

**(a) Three bottlenecks.** Andheri | Evening is on time 8.2627% of the time, Koramangala | Evening 30.5785% and Whitefield | Lunch 51.4986%. The fourth-lowest cell, Powai | Evening, is at 70.1717%, which is 70.1717 - 51.4986 = 18.6731 points above the third.

**(b) Lowest groups.** Evening is the lowest band (54.2256%), Fruits & Vegetables the lowest category (62.8239%) and Andheri the lowest cluster (64.9351%). Whitefield's cluster average of 76.5722% hides that its lunch cell is only 51.4986%.

**(c) Boundary.** `on_time_pct` (<= 10) is 77.9025% but `on_time_pct_strict` (< 10) is 65.0905%, a gap of 77.9025 - 65.0905 = 12.8120 points. Orders taking exactly 10 minutes decide this, so the rule must be written down.

**(d) Test 1.** H0: mean delivery time of other orders >= mean of bottleneck orders. H1: it is lower. Alpha = 0.05. Means are 8.1374 and 12.0907 minutes, t = -52.8482, one-tailed p = 0.0000 (rounded to 4 decimals). We reject H0. A Type I error would mean funding fixes for cells that are not really slower. The p-value overstates the evidence because the three cells were chosen for looking worst before being tested.

**(e) Test 2.** H0: Thane mean >= Powai mean. H1: Thane is faster. Alpha = 0.05. Means are 8.2602 and 8.3104 minutes, p = 0.2697, so we fail to reject H0. This is not proof they are equal; the data only fails to show a difference. A Type II error would mean Thane really is faster and we missed it, and so missed something Powai could learn from Thane.

**(f) Cause.** A cell shows where the promise breaks, not why. This is correlation, not causation. A possible lurking variable is rider shortage from local traffic or road works.
