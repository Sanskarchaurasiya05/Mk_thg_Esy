import json
from pathlib import Path


def to_json(report):
    return json.dumps(report, indent=2)


def save_report(report, path):
    out = Path(path)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(to_json(report) + "\n", encoding="utf-8")
    return out