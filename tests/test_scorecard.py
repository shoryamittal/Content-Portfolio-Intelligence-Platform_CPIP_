from io import StringIO

import pytest

from scripts.scorecard import SAMPLE, summarize

HEADER = "genre_name,total_investment,total_revenue\n"


def test_returns_use_total_investment_and_preserve_cents():
    data = StringIO(HEADER + '"A,B",1.00,2.01\n"A,B",9.00,9.00\nZero,0,1\n')
    first, second = summarize(data)
    assert first == {"genre_name": "A,B", "titles": 2, "investment": "10.00",
                     "revenue": "11.01", "roi_percent": "10.10"}
    assert second["roi_percent"] is None


@pytest.mark.parametrize("row", [",1,2", "A,1", "A,1,2,3", "A,,1", "A,NaN,1",
                                 "A,-1,2", "A,1,Infinity"])
def test_bad_row_reports_location(row):
    with pytest.raises(ValueError, match="Line 2"):
        summarize(StringIO(HEADER + row))


def test_missing_header():
    with pytest.raises(ValueError, match="genre_name"):
        summarize(StringIO("title,total_revenue\n"))


def test_bundled_scorecard():
    with SAMPLE.open(encoding="utf-8-sig", newline="") as source:
        assert sum(item["titles"] for item in summarize(source, "content_type")) == 50000
