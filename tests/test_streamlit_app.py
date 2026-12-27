"""Exercise the public Streamlit entry point and both data models."""
from pathlib import Path

from streamlit.testing.v1 import AppTest


def test_dashboard_modes():
    script = Path(__file__).resolve().parents[1] / "app.py"
    app = AppTest.from_file(str(script), default_timeout=45).run()
    assert not app.exception
    assert not app.error
    assert app.sidebar.radio[0].value.startswith("CPIP")

    genres = app.sidebar.selectbox[0]
    selected = genres.options[1]
    genres.select(selected).run()
    assert not app.exception
    assert not app.error
    matrix = next(df.value for df in app.dataframe if "Genre" in df.value.columns)
    assert set(matrix["Genre"]) == {selected}

    mode = app.sidebar.radio[0]
    mode.set_value(next(option for option in mode.options if option.startswith("EcoMetrics"))).run()
    assert not app.exception
    assert not app.error
    assert any("Effluent Quality" in df.value.columns for df in app.dataframe)
