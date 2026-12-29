"""Export/model checks; no Power BI Desktop runtime required."""
from pathlib import Path
import json
import re

import pandas as pd
import pytest

from data_modeler import DataModeler
from scripts.export_powerbi import export_model
from data_modeler import DomainMode

ROOT = Path(__file__).resolve().parents[1]


@pytest.mark.parametrize("domain,fact_name,dax", [
    (DomainMode.CINEMETRICS, "fact_movie_performance", "CPIP_Entertainment_Measures.dax"),
    (DomainMode.ECOMETRICS, "fact_facility_operations", "EcoMetrics_Industrial_Measures.dax"),
])
def test_powerbi_export_schema(tmp_path, domain, fact_name, dax):
    export_model(tmp_path, domain)
    folder = tmp_path / domain.value
    tables = {p.stem: pd.read_csv(p) for p in folder.glob("*.csv")}
    text = (ROOT / "powerbi" / dax).read_text()
    for table, column in re.findall(r"\b((?:fact|dim)_\w+)\[([\w]+)\]", text):
        assert column in tables[table].columns, (table, column)
    fact = tables[fact_name]
    relationships = (
        [("dim_movies", "content_id"), ("dim_genres", "genre_id"), ("dim_creatives", "content_id")]
        if domain == DomainMode.CINEMETRICS
        else [("dim_facilities", "facility_id"), ("dim_calendar", "date"), ("dim_time", "date_key")]
    )
    for dimension, key in relationships:
        lookup = tables[dimension][key]
        assert lookup.is_unique and lookup.notna().all()
        assert set(fact[key]).issubset(lookup)
    if domain == DomainMode.ECOMETRICS:
        calendar = pd.to_datetime(tables["dim_calendar"]["date"])
        assert list(calendar) == list(pd.date_range(calendar.min(), calendar.max(), freq="D"))


def test_sample_title_matches_browser():
    result = DataModeler().model_movie_domain()
    row = result["fact_table"].set_index("content_id").loc[1]
    assert row["total_investment"] == 244_000_000
    assert row["other_content_cost"] == 8_000_000
    assert row["contribution_profit"] == pytest.approx(-47_869_570.374981135)
    assert row["content_roi"] == pytest.approx(-0.19618676383188987)
    assert row["decision"] == "COST_REVIEW"


def test_all_title_economics_match_the_browser_catalog():
    rows = pd.DataFrame(json.loads((ROOT / "dashboard/catalog.json").read_text())).set_index("content_id")
    result = DataModeler().model_movie_domain()
    facts = result["fact_table"].set_index("content_id")
    for field in ("total_investment", "contribution_profit", "content_roi"):
        assert list(facts[field]) == pytest.approx(list(rows[field]))
    assert list(facts["decision"]) == list(rows["decision"])
