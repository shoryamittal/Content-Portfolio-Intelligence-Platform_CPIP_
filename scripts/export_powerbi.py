"""Export the two existing DataModeler outputs for reproducible Power BI import."""
import argparse
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from data_modeler import DataModeler, DomainMode


def export_model(output: Path, domain: DomainMode) -> None:
    result = DataModeler().load_and_model(domain.value)
    folder = output / domain.value
    folder.mkdir(parents=True, exist_ok=True)
    fact_name = "fact_movie_performance" if domain == DomainMode.CINEMETRICS else "fact_facility_operations"
    for name, frame in {fact_name: result["fact_table"], **result["dimension_tables"]}.items():
        frame.to_csv(folder / f"{name}.csv", index=False)
        print(f"{folder / (name + '.csv')}: {len(frame):,} rows")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--domain", choices=["both", *[m.value for m in DomainMode]], default="both")
    args = parser.parse_args()
    for domain in DomainMode:
        if args.domain in ("both", domain.value):
            export_model(args.output, domain)
