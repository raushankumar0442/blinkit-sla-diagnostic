# Data dictionary

| table | column | meaning | unit or allowed values | owning team | data-quality risk |
|---|---|---|---|---|---|
| orders_raw | order_id | Order number | integer | Data Engineering | 60 exact duplicate rows would double-count orders. |
| orders_raw | store_id | Dark store that served the order | integer 1 to 12 | Store Operations | A wrong mapping would credit delay to the wrong store. |
| orders_raw | cluster | Dark-store cluster | 6 clusters after cleaning | Store Operations | 17 raw spellings would split one cluster into several. |
| orders_raw | city | City of the order | Mumbai, Bengaluru | Regional Operations | A city-wide view hides differences between clusters. |
| orders_raw | category | Product category | 5 categories after cleaning | Category Management | 10 raw spellings would split categories; one label per order may hide mixed baskets. |
| orders_raw | order_ts | Order timestamp | YYYY-MM-DD HH:MM:SS | Data Engineering | A time-zone or clock error would put orders in the wrong band. |
| orders_raw | items | Items in the order | count, 1 or more | Category Management | Item count ignores bulk or fragile items that take longer to pick. |
| orders_raw | distance_km | Store to customer distance | km, valid up to 10 | Last-Mile Operations | 42 impossible values (over 10 km), replaced by median 1.8 km. |
| orders_raw | riders_per_open_order | Riders online per open order | ratio above 0 | Fleet Management | Moves closely with evening demand (correlation -0.9607), so its separate effect is unreliable. |
| orders_raw | delivery_min | Minutes from order to delivery | minutes, valid up to 90 | Last-Mile Operations | 266 blanks (dropped) and 23 impossible values (replaced by median 9.0). |
