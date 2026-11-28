# Metric definitions and limitations

## Inventory KPIs
- **Inventory value**: sum(on-hand quantity × unit cost), across the demo SKUs.
- **Below reorder point**: count of SKUs whose current on-hand units are at or below their configured reorder point.
- **Critical stock**: count of items at or below 50% of reorder point.
- **Stock cover**: on-hand quantity divided by average daily demand, in days.

## Replenishment heuristic
Target stock = average daily demand × (supplier lead-time days + 14-day coverage window). Recommended order = max(0, target stock − on-hand). The 14-day window is a demo parameter, not an optimized policy.

## Supplier risk score
Score = clamp(0, 100, (100 − on-time percentage) × 0.65 + defect percentage × 5 + lead-time variability × 3). Higher score means higher risk. Bands: low <25, medium 25–44.9, high ≥45.

## Forecast baseline
A flat forecast equal to the mean of the latest 7 available sales observations. This baseline is intentionally simple; evaluate against rolling-origin holdouts before considering a production model.

## Caveats
All thresholds are illustrative. Scores are heuristics and are not statistically calibrated. Dataset is synthetic. No live supply chain feeds, purchase execution, or ERP connections are implemented.
