# CPIP architecture and data models

[Back to the quick start](../README.md)

All example metrics below are simulated. The Python analytics pipeline and the browser demo use separate inputs.

## ⚙️ Core Architecture & The 5 Enterprise Components

```
                          ┌────────────────────────────────────────┐
                          │     RAW TELEMETRY / CATALOG INGESTION   │
                          │   industrial_raw_factory_logs.csv / json    │
                          └───────────────────┬────────────────────┘
                                              │
                                              ▼
                          ┌────────────────────────────────────────┐
                          │    DATA MODELER & HYGIENE CHECKPOINTS  │
                          │            (data_modeler.py)           │
                          │  - Checkpoint 1: String Normalization  │
                          │  - Checkpoint 2: Grouped Null Imputation│
                          │  - Checkpoint 3: Boundary Anomaly Tag   │
                          └───────────────────┬────────────────────┘
                                              │
                    ┌─────────────────────────┴─────────────────────────┐
                    ▼                                                   ▼
     ┌─────────────────────────────┐                     ┌─────────────────────────────┐
     │  ECOMETRICS STAR SCHEMA     │                     │  CINEMETRICS STAR SCHEMA    │
     │  Fact: fact_facility_ops    │                     │  Fact: fact_movie_perf      │
     │  Dims: dim_facilities,      │                     │  Dims: dim_movies,          │
     │        dim_time, dim_alerts │                     │        dim_genres, dim_cast │
     └──────────────┬──────────────┘                     └──────────────┬──────────────┘
                    └─────────────────────────┬─────────────────────────┘
                                              │
                                              ▼
                          ┌────────────────────────────────────────┐
                          │       EXECUTIVE ANALYTICS ENGINE       │
                          │         (analytics_engine.py)          │
                          │  - Data Quality Profiler (DQI: 0-100%) │
                          │  - Water-to-Energy Ratios (WER L/kWh)  │
                          │  - Bayesian Ratings & Genre ROI Yield  │
                          │  - OpEx Cost Optimization Projections  │
                          └───────────────────┬────────────────────┘
                                              │
                    ┌─────────────────────────┴─────────────────────────┐
                    ▼                                                   ▼
     ┌─────────────────────────────┐                     ┌─────────────────────────────┐
     │  STREAMLIT INTERACTIVE APP  │                     │  AUTOMATED EXECUTIVE REPORT │
     │          (app.py)           │                     │(executive_analytical_summary│
     │  - Dual-Domain Matrix Switch│                     │            .md)             │
     │  - Plotly Time-Series & Anom│                     │  - Natural Language Insights│
     │  - Real-time Audit Trail    │                     │  - Downloadable Markdown    │
     └─────────────────────────────┘                     └─────────────────────────────┘
```

---

### Component 1: Concurrent Industrial Generator (`industrial_generator.py`)
- Synthesizes 6,000+ sequential 15-minute observations across 5 global facility hubs (Naperville IL, Gary IN, Pune India, Antwerp Belgium, Monterrey Mexico).
- Injects controlled, realistic industrial anomalies to stress-test data validation:
  - **Missing Data (NaNs):** Unreported water flow and chemical volumes.
  - **Sensor Faults:** Sudden artificial temperature excursions (overheating up to 148°C or cryogenic detached sensor readings at -45°C).
  - **Chemical Breaches:** Critical overdosing (>145 mg/L) or backflow meter errors (<0 mg/L).
  - **Dirty Text Aliases:** Tests normalization with un-sanitized facility aliases (`facility_a`, `FAC_A`, ` Facility_A `, `monterrey_e`).

### Component 2: Enterprise Star Schema Dimensional Engine (`data_modeler.py`)
Structures incoming datasets into relational dimensional models based on active mode:
- **Industrial Sustainability Mode (EcoMetrics)**:
  - `fact_facility_operations`: `operation_id`, `facility_id`, `date_key`, `shift_id`, `water_volume_liters`, `energy_consumption_kwh`, `chemical_dosing_mg_l`, `sensor_temperature_c`, `outflow_quality_score`, `water_energy_ratio`, `is_anomaly`.
  - `dim_facilities`: Location, geographic region, industry sector (Food & Bev, Heavy Mfg, Refinery, Pharma, Data Center Cooling), target KPI benchmark.
  - `dim_time`: Date, year, quarter, month, day, hour, shift (Morning, Afternoon, Night), is_weekend.
  - `dim_alerts`: Safe operating boundaries, units, priority levels (CRITICAL, HIGH, MEDIUM), escalation protocols.
- **CineMetrics Media Mode**:
  - `fact_movie_performance`: Revenue, budget, licensing cost, marketing spend, net profit, ROI, watch hours, completion rate.
  - `dim_movies`, `dim_genres`, `dim_creatives`.

### Component 3: Advanced Analytics Engine & Data Quality Profiler (`analytics_engine.py`)
- **Mandatory Data Quality Index (DQI Profiler)**: Evaluates Completeness (35%), Range Validity (30%), Outlier Proportion (20%), and Schema Drift (15%) to output a verified composite score (e.g., **99.7% Grade A+**).
- **Industrial Metrics**: Calculates Water-to-Energy Ratios (WER in L/kWh), freshwater volumetric conservation (36.08M Liters saved vs unmanaged baselines), and annual utility cost savings ($144,476 USD) across industrial utility tariffs.
- **Media Metrics**: Computes Bayesian Weighted Ratings using the IMDb statistical formula and tracks YoY revenue acceleration.

### Component 4: Automated Executive Markdown Report (`executive_analytical_summary.md`)
Automatically emitted whenever processing completes:
- Complete DQI score breakdown and schema drift validation.
- High-level KPI tables highlighting optimization focus areas.
- Automated natural-language recommendations advising leadership on sensor calibrations, chemical dosing, and capital allocation.

### Component 5: Interactive UI Layer (`app.py`)
- Built with **Streamlit** and **Plotly**.
- Top-of-sidebar toggle switch between **EcoMetrics** and **CineMetrics**.
- Real-time KPI cards, dual-axis telemetry trends, category benchmark bars, sensor excursion scatter plots with safe-zone boundary overlays, and direct report download.

---

## 📊 Power BI Enterprise Analytics & DAX Semantic Layer

The framework features complete enterprise Power BI integration, featuring production DAX measures and signature executive visuals:

- **Executive KPI Target Gauges**: Plotly / Power BI bullet dials comparing observed performance against target hurdles (Portfolio ROI hurdle 150%, WER benchmark 48.0 L/kWh, DQI SLA 95%).
- **Financial & Volumetric Waterfall Reconciliation Bridge**: Step-by-step value reconciliation from top-line inflows down to net contribution profit and clean discharge effluent.
- **Hierarchical Decomposition Tree**: Interactive multi-level drilldown paths (Genre ➔ Format ➔ Decision ➔ Title, or Sector ➔ Facility ➔ Shift ➔ Anomaly).
- **Production DAX Measure Libraries**:
  - [`powerbi/CPIP_Entertainment_Measures.dax`](../powerbi/CPIP_Entertainment_Measures.dax): Capital allocation, Bayesian ratings, unit economics, churn defense, and YoY velocity.
  - [`powerbi/EcoMetrics_Industrial_Measures.dax`](../powerbi/EcoMetrics_Industrial_Measures.dax): Water treatment volume, WER efficiency, compliance rates, closed-loop savings, and OpEx optimization.
  - [`powerbi/PowerBI_Data_Model_Guide.md`](../powerbi/PowerBI_Data_Model_Guide.md): 4-page executive report blueprint and Star Schema semantic model guide.

---

