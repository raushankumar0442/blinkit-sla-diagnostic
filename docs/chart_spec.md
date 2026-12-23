# Chart specification

## Chart 1: Where does the promise break?
- **Type and rule:** heatmap, a comparison across two categories.
- **Axes:** x = time band (Morning, Lunch, Afternoon, Evening); y = cluster. Cell value = on-time rate (%).
- **Baseline:** colour scale runs from 0 to 100. A truncated scale would exaggerate gaps (lie factor above 1).
- **Colour:** one hue (blue), darker for a lower on-time rate; values printed in cells. No rainbow.

| cell | orders | on_time_pct | mean_delivery_min |
|---|---|---|---|
| Andheri / Evening | 472 | 8.2627 | 13.6377 |
| Koramangala / Evening | 484 | 30.5785 | 11.8079 |
| Whitefield / Lunch | 367 | 51.4986 | 10.4741 |
| Powai / Evening | 466 | 70.1717 | 9.4871 |
| HSR Layout / Evening | 458 | 72.0524 | 9.3166 |
| Thane / Evening | 452 | 73.0088 | 9.2854 |
| Whitefield / Evening | 425 | 75.5294 | 9.1506 |
| HSR Layout / Morning | 306 | 89.5425 | 7.7614 |
| Thane / Morning | 338 | 89.9408 | 7.7751 |
| Thane / Lunch | 379 | 90.2375 | 7.8971 |
| Powai / Afternoon | 278 | 90.2878 | 7.7266 |
| Powai / Lunch | 378 | 90.4762 | 7.7169 |
| Koramangala / Lunch | 397 | 90.9320 | 7.8942 |
| Whitefield / Afternoon | 314 | 91.0828 | 7.7006 |
| HSR Layout / Lunch | 374 | 91.4439 | 7.8824 |
| Whitefield / Morning | 341 | 91.4956 | 7.7801 |
| Thane / Afternoon | 280 | 91.7857 | 7.6821 |
| Andheri / Afternoon | 317 | 91.7981 | 7.6877 |
| HSR Layout / Afternoon | 318 | 91.8239 | 7.7327 |
| Andheri / Morning | 297 | 91.9192 | 7.7576 |
| Andheri / Lunch | 377 | 92.0424 | 7.7772 |
| Powai / Morning | 315 | 92.0635 | 7.7968 |
| Koramangala / Morning | 317 | 92.4290 | 7.6120 |
| Koramangala / Afternoon | 284 | 92.6056 | 7.6268 |

## Chart 2: Which category is weakest?
- **Type and rule:** sorted horizontal bar, a comparison.
- **Axes:** x = on-time rate (%); y = category.
- **Baseline:** zero, because bar length encodes the value.
- **Colour:** orange for Fruits & Vegetables, grey for the rest (colour-blind friendly).

| category | orders | on_time_pct | mean_delivery_min |
|---|---|---|---|
| Fruits & Vegetables | 1891 | 62.8239 | 9.9476 |
| Dairy & Bread | 2645 | 81.8526 | 8.4019 |
| Snacks & Beverages | 2091 | 81.9703 | 8.4495 |
| Household | 1064 | 82.2368 | 8.3214 |
| Personal Care | 1043 | 82.6462 | 8.3854 |

## Chart 3: Which fix saves the most minutes?
- **Type and rule:** sorted horizontal bar, a comparison.
- **Axes:** x = estimated minutes saved in four weeks; y = fix.
- **Baseline:** zero, so the lie factor stays at 1.
- **Colour:** a separate hue per fix, with direct labels.

| fix | minutes saved |
|---|---|
| shorter_radius_0_5km | 9028.5037 |
| evening_peak_capacity | 7017.7456 |
| fruits_veg_picking | 2960.5123 |

## Dashboard
A tiled layout with Chart 1 across the top and Charts 2 and 3 side by side below. Clicking a cluster or band in Chart 1 filters Chart 2 (this needs order-level data behind it). Chart 3 stays fixed because its estimates cover the whole dataset. The reader gets a city filter.
