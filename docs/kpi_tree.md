# KPI tree

**North Star: on-time delivery rate** (`on_time_pct`, share of orders with `delivery_min <= 10`) = **77.9025%**
Owner: Regional Operations Director

## Influencing metrics

| Metric | Formula / column | Value | How it moves the North Star | Owner |
|---|---|---|---|---|
| Evening-peak order share | evening_peak_orders / rows_clean | 2757 / 8734 = 31.57% | Evening orders queue longer, so a larger share pulls on-time down. | Demand Planning Lead |
| Fruits and vegetables share | fruits_veg_orders / rows_clean | 1891 / 8734 = 21.65% | These orders are on time less often, so picking delays lower the rate. | Dark Store Operations Lead |
| Mean delivery time | mean_delivery_min | 8.7362 min | A lower mean moves more orders inside 10 minutes. | Last-Mile Operations Lead |
| Daily order volume | rows_clean / distinct_order_dates | 8734 / 28 = 311.93 | More volume on the same capacity can lengthen queues. | Growth Lead |

## Guardrails

| Metric | Value | How pushing the North Star could damage it | Owner |
|---|---|---|---|
| on_time_pct_strict | 65.0905% | Effort may go only to moving 11-minute orders to 10, leaving the stricter rate flat. | Service Quality Lead |
| median_delivery_min | 9.0000 min | Prioritising borderline orders could slow the typical order. | Fleet Manager |
| Blank share (blank_delivery_min / rows_after_dedupe) | 266 / 9000 = 2.96% | Staff under pressure may leave late deliveries unrecorded. | Data Engineering Lead |

This tree is **descriptive**: it shows what happened in the four weeks. Part C adds an explanatory regression and sized fixes, which move towards a prescriptive view but do not prove cause.
