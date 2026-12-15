# Day 27 - Business KPIs and Metrics

Calculates Revenue, Growth Rate, Churn Rate, and Avg Order Value
from sample business data, with current vs prior period comparison.

## What it does
- Calculates 4 KPIs from orders data
- Builds KPI table: Current, Prior, Change, % Change
- Color codes: Green = improved, Red = declined
  (Churn is flipped: up = red, down = green)
- Prints plain-language summary for a manager
- Exports styled table to `kpi_summary.html`

## How to run
python kpi_summary.py
# Then open kpi_summary.html in browser