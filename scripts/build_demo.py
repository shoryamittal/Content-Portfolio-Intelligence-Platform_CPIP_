"""Package the dashboard and catalogue for offline use without an HTTP server."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DASHBOARD = ROOT / "dashboard"


def build():
    html = (DASHBOARD / "index.html").read_text(encoding="utf-8")
    for name in ("styles.css", "studio.css"):
        css = (DASHBOARD / name).read_text(encoding="utf-8")
        html = html.replace(f'<link rel="stylesheet" href="{name}">', f"<style>{css}</style>")
    for name in ("returns.js", "copilot_engine.js", "demo_metrics.js", "app.js"):
        code = (DASHBOARD / name).read_text(encoding="utf-8")
        if name == "app.js":
            fetch = "const res = await fetch('catalog.json');"
            if fetch not in code:
                raise ValueError("Catalog loader changed. Update the standalone build.")
            catalog = (DASHBOARD / "catalog.json").read_text(encoding="utf-8").replace("<", "\\u003c")
            code = code.replace(fetch, "const res = {ok:true, json:async () => " + catalog + "};")
        html = html.replace(f'<script src="{name}"></script>', f"<script>{code}</script>")
    (ROOT / "docs" / "CinePulse-Demo.html").write_text(html, encoding="utf-8")


if __name__ == "__main__":
    build()
