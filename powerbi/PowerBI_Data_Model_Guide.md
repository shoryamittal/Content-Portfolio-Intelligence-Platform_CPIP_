# Power BI: reproducible model import

This guide uses the **50-title illustrative catalogue** and **6,000 synthetic factory observations** in this repository. Neither is observed business performance. The separately generated 50,000-row OTT scorecard has its own schema and measures; see [OTT blueprint](README.md). Do not combine unrelated datasets as if their IDs refer to the same titles.

## 1. Export then import

From the repository root, install the Python requirements and run:

```sh
python scripts/export_powerbi.py powerbi-export
```

The command writes the current modeled fact and dimension tables as CSVs into `powerbi-export/cinemetrics/` and `powerbi-export/ecometrics/`. Use **Get Data → Text/CSV** in Power BI Desktop to load one domain at a time. Keep the table names identical to the file names. Use whole numbers for identifiers, date (without time) for the daily dates, date/time for timestamps, decimal numbers for financials and telemetry, and Boolean for `is_anomaly`.

## 2. Relationship contract

Create single-direction relationships from the listed lookup tables to the fact. Do not join tables using names or nonexistent keys.

| Domain | Lookup | Fact | Key | Cardinality |
|---|---|---|---|---|
| CineMetrics | dim_movies | fact_movie_performance | content_id | one-to-one at the single-title snapshot grain |
| CineMetrics | dim_genres | fact_movie_performance | genre_id | one-to-many |
| CineMetrics | dim_creatives | fact_movie_performance | content_id | one-to-one at the single-title snapshot grain |
| EcoMetrics | dim_facilities | fact_facility_operations | facility_id | one-to-many |
| EcoMetrics | dim_calendar | fact_facility_operations | date | one-to-many |
| EcoMetrics (optional time/shift slicer) | dim_time | fact_facility_operations | date_key | one-to-many (minute grain) |

Power BI may configure one-to-one relationships with bidirectional filters; keep unrelated dimensions unconnected. `dim_alerts` is a threshold reference table only: the fact can have multiple simultaneous anomaly tags and no `alert_id` foreign key. Use `anomaly_category` or `is_anomaly` from the fact instead.

Only **dim_calendar[date]** is a unique, contiguous daily date column suitable for marking as the industrial date table. `dim_time[date]` repeats for intraday observations. The media dataset is a lifetime title snapshot: release year is a cohort filter, not the date on which revenue was received. It cannot answer prior-calendar-year revenue questions.

## 3. DAX and reconciled visuals

Create the measures in [CPIP_Entertainment_Measures.dax](CPIP_Entertainment_Measures.dax) on the media fact and [EcoMetrics_Industrial_Measures.dax](EcoMetrics_Industrial_Measures.dax) on the industrial fact. Import the measures one by one; format the ROI, margin and compliance fractions as percentages. Completion and rewatch are already stored as 0–100 percentages; do not multiply them by 100 again.

- Media: use total revenue, total investment and portfolio ROI. Investment = **total content cost + marketing**. Content cost includes production budget, licensing and other content overhead. Contribution profit = revenue − investment. Portfolio ROI = sum of profits divided by sum of investments, not mean title ROI.
- Industrial: use water treated, energy used, water/energy ratio, and anomaly excursion rate. The savings formulas apply fixed illustrative assumptions; they are not audited conservation values or actual savings. A compliance percentage is a model threshold statistic, not certification.
- Use title, release cohort, genre, facility, daily date (industrial only), or shift slicers. The title-level browser decision heuristic is illustrative and does not reproduce the full warehouse decision engine.

## 4. Reviewer checksum: one title

Filter the imported media model to Inception (content ID 1 in the supplied catalogue).

| Measure | Expected sample result |
|---|---:|
| Total Gross Revenue | ₹196,130,429.63 |
| Total Production Budget | ₹53,000,000 |
| Total Licensing Overhead | ₹40,000,000 |
| Other Content Cost | ₹8,000,000 |
| Total Marketing Spend | ₹143,000,000 |
| Total Capital Deployed | ₹244,000,000 |
| Net Contribution Profit | −₹47,869,570.37 |
| Portfolio Content ROI | −19.62% |

The amounts use the illustrative dashboard's INR display convention, not actual title revenue. In the browser, open Inception to see the same total investment and ROI.

## 5. Validation and limits

Run `python -m pytest tests/test_powerbi_contract.py`. It verifies the export columns referenced by DAX, relationship keys, daily calendar grain, and the sample financial arithmetic. This does not execute or render Power BI Desktop. Import and check the measures above before sharing a workbook with a reviewer; no tested PBIX is included.
