# Part C findings

## (a) Recommended priority

1. **Evening-peak rider capacity** (7017.7456 minutes). It targets the two worst cells, Andheri | Evening and Koramangala | Evening.
2. **Fruits and vegetables picking** (2960.5123 minutes). It targets the lowest category (62.8239% on time).
3. **Cut delivery distance by 0.5 km** (9028.5037 minutes).

On minutes alone, the shorter radius ranks first. I place it third because it spreads a saving of about 9028.5037 / 8734 = 1.03 minutes over every order, is not aimed at any bottleneck, and is likely to need new or relocated stores (an assumption; the data holds no cost figures).

None of the three is aimed at Whitefield | Lunch (51.4986%). It needs its own investigation; cause unknown.

## (b) Full versus final model

In the full model the riders coefficient is +0.2662, which reads as "more riders, slower delivery". That sign makes no sense. Riders and evening_peak have a correlation of -0.9607, so the model cannot separate them. Dropping riders barely changes R-squared (0.6792 to 0.6790), and the evening coefficient moves from 2.7852 to 2.5454. Items and distance are almost uncorrelated (-0.0158).

## (c) Flagged cluster

Andheri has a mean residual of 0.9345 minutes, above the 0.5 threshold. Its orders are slower than the model predicts, so something specific to Andheri is missing. Cause unknown.

## (d) A/B test for the first fix

- **Randomised unit:** store-evening (one store on one evening) in the Andheri and Koramangala stores.
- **Control:** normal rider roster. **Test:** added evening riders.
- **Metric:** evening on_time_pct (<= 10), computed per store-evening.
- **H0:** test on-time rate <= control. **H1:** test rate is higher. **Alpha:** 0.05.
- **Guardrails:** median delivery time and blank share.

**Caveat:** the evening coefficient is a correlation. Traffic or order mix may also differ in the evening, so added riders may save less than 2.5454 minutes per order.
