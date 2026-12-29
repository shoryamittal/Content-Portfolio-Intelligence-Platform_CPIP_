# CPIP · Content Portfolio Intelligence Platform

Which titles earn back their budgets? Compare 50 simulated titles in CinePulse or use your own CSV to calculate returns by genre. No account or installation needed.

**[Open the dashboard](https://cpip-cinepulse.xforetraders.chatgpt.site/)** · **[Try the CSV calculator](https://cpip-cinepulse.xforetraders.chatgpt.site/#returns)** · [Download the offline demo](https://github.com/shoryamittal/Content-Portfolio-Intelligence-Platform_CPIP_/raw/refs/heads/main/docs/CinePulse-Demo.html) · [Release notes](docs/releases/v2.5.0.md)

[![CinePulse overview showing sample portfolio performance](docs/overview.jpg)](https://cpip-cinepulse.xforetraders.chatgpt.site/)

## Try a two-title portfolio

1. [Download the example CSV](https://github.com/shoryamittal/Content-Portfolio-Intelligence-Platform_CPIP_/raw/refs/heads/main/examples/titles.csv) and open [Analyse CSV](https://cpip-cinepulse.xforetraders.chatgpt.site/#returns).
2. Choose the file. The first title earned 200 on 100 invested. The other earned 900 on 900. Together they returned **10%**.
3. Change the second revenue to 800 and reopen the file. The portfolio now breaks even.

The calculator runs locally in your browser. It accepts UTF-8 CSV files up to 25 MB with up to 250 genres. It shows a separate table and leaves the demo catalogue unchanged. Use the [Python tool](#analyse-your-own-csv) to group by language or format, or process larger files.

## Run the interactive demo

Open the standalone HTML in a browser, or run the [source ZIP](https://github.com/shoryamittal/Content-Portfolio-Intelligence-Platform_CPIP_/archive/refs/heads/main.zip) locally with Python 3.11 or 3.12. The dashboard requires no database or API key.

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

The catalogue uses familiar titles with illustrative metrics. Alerts and projections are examples. Title and portfolio ROI use contribution profit divided by all-in investment (content cost including overhead, plus marketing). The title decisions are a transparent demo heuristic combining ROI and completion, not the full warehouse decision model. The built-in assistant uses [local JavaScript rules](dashboard/copilot_engine.js). Fonts and poster images may load from external sites.

| Sample | What to use it for |
| --- | --- |
| [50-title JSON catalogue](dashboard/catalog.json) | Search, comparison and export in the browser demo |
| [50,000-row scorecard](data/analytics/content_performance_scorecard.csv) | Larger analytical exercises in Python or Power BI |
| [Factory logs](industrial_raw_factory_logs.csv) | Data quality exercises in the companion EcoMetrics example |

The browser loads the JSON catalogue, with a smaller embedded fallback if loading fails. The standalone HTML includes the full 50-title catalogue.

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

The Python tests start their own local server. Run `node --test tests/returns.test.cjs` with Node 22 or later to check the browser calculations. For the separate dashboard server with health checks, run `python serve_dashboard.py 8080` on a trusted network. It listens on all interfaces. Export model tables with `python scripts/export_powerbi.py powerbi-export` and follow the [Power BI guide](powerbi/PowerBI_Data_Model_Guide.md) for exact joins and a reproducible title checksum. No Power BI Desktop workbook execution is claimed.

## Help improve CPIP

[Share a use case](https://github.com/shoryamittal/Content-Portfolio-Intelligence-Platform_CPIP_/issues/new?template=field-report.md) or [report a problem](https://github.com/shoryamittal/Content-Portfolio-Intelligence-Platform_CPIP_/issues/new?template=bug.md). Include the workflow and what happened. Use fictional data for reproductions and keep private files out of public issues.

[Architecture](docs/architecture.md) · [Contributing](CONTRIBUTING.md) · [Test runs](https://github.com/shoryamittal/Content-Portfolio-Intelligence-Platform_CPIP_/actions/workflows/tests.yml) · [MIT licence](LICENSE)
