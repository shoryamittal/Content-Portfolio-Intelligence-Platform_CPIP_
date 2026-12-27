# CPIP · Content Portfolio Intelligence Platform

Which titles earn back their budgets? What changes when marketing costs rise? CPIP is an open-source analytics project for exploring these questions with a sample streaming catalogue.

[Download the standalone HTML demo](https://github.com/shoryamittal/Content-Portfolio-Intelligence-Platform_CPIP_/raw/refs/heads/main/docs/CinePulse-Demo.html) · [Source ZIP](https://github.com/shoryamittal/Content-Portfolio-Intelligence-Platform_CPIP_/archive/refs/heads/main.zip) · [Sample data](dashboard/catalog.json) · [Architecture](docs/architecture.md) · [Contribute](CONTRIBUTING.md) · [MIT licence](LICENSE)

![CinePulse overview showing sample portfolio performance](docs/overview.jpg)

## Run the interactive demo

For the fastest start, download the standalone HTML above and open it in a browser. To run the source instead, use Python 3.11 or 3.12. The browser dashboard uses the standard library and bundled data. No database, account or API key is required.

```sh
git clone https://github.com/shoryamittal/Content-Portfolio-Intelligence-Platform_CPIP_.git
cd Content-Portfolio-Intelligence-Platform_CPIP_
python3 -m http.server 8080 --bind 127.0.0.1 --directory dashboard
```

If you downloaded the ZIP, extract it, open a terminal in the extracted folder and run just the last command. On Windows, replace `python3` with `py`. Open [localhost:8080](http://127.0.0.1:8080/) and press Ctrl+C in the terminal to stop the server.

1. Choose **Movies** or **Series** in the overview to recalculate totals. Open **Content Explorer** and search for **Inception**. Select the card to inspect its costs and revenue.

![Content explorer with title filters](docs/movies.jpg)

2. In **Head-to-Head Arena**, compare two titles and see how their performance differs.
3. Open **Budget simulator** and change the budget. Watch how the projected outcome changes.

![Budget controls and projected results in the simulator](docs/simulator.jpg)

## What the numbers mean

The catalogue uses familiar titles with illustrative metrics. Alerts and projections are examples. The built-in assistant uses [local JavaScript rules](dashboard/copilot_engine.js). Fonts and poster images may load from external sites.

| Sample | What to use it for |
| --- | --- |
| [50-title JSON catalogue](dashboard/catalog.json) | Search, comparison and export in the browser demo |
| [50,000-row scorecard](data/analytics/content_performance_scorecard.csv) | Larger analytical exercises in Python or Power BI |
| [Factory logs](industrial_raw_factory_logs.csv) | Data quality exercises in the companion EcoMetrics example |

The browser loads the JSON catalogue, with a smaller embedded fallback if loading fails. The CSV check counts non-empty lines after the header. It does not replace the catalogue or recalculate metrics.

## Analyse your own CSV

Run this from the repository root with Python 3.11 or 3.12. No packages needed.

```sh
python3 scripts/scorecard.py --group content_type
```

The sample contains 32,545 movie rows and 17,455 series rows. The simulated portfolio returns are −22.03% and −23.19% respectively. To reproduce the calculation on a smaller dataset, save this as `titles.csv` in UTF-8.

```csv
genre_name,total_investment,total_revenue
Drama,100,200
Drama,900,900
```

Run `python3 scripts/scorecard.py titles.csv`. The two titles together earned 1,100 on 1,000 invested, so the result is **10%**. Averaging the two individual returns would incorrectly give 50%.

Include one row per title in a single currency. Use `genre_name` (default), `content_type` or `language` as the grouping column. The script reads one row at a time and keeps totals per group. JSON amounts and percentages are decimal strings rounded to two places. Zero investment gives a null return. Invalid rows stop processing with a line number.

## Python analytics and development

From the project root, create an isolated environment. On Windows use `py -m venv .venv` and activate with `.venv\Scripts\Activate.ps1` in PowerShell.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt pytest
python -m pytest -q
python -m streamlit run app.py
```

The tests start their own local server. For the separate dashboard server with health checks, run `python serve_dashboard.py 8080` on a trusted network. It listens on all interfaces. See the [Power BI guide](powerbi/PowerBI_Data_Model_Guide.md) for reporting.

## Help improve CPIP

Try the walkthrough and [report where you got stuck](https://github.com/shoryamittal/Content-Portfolio-Intelligence-Platform_CPIP_/issues). Include the title, filter settings and expected result so someone else can reproduce it. See [contributing](CONTRIBUTING.md) and the [release notes](CHANGELOG.md).
