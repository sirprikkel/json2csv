"""
converter.py — JSON naar CSV conversiologica
"""
import csv
import json
from typing import List, Dict, Any


def flatten_value(value: Any) -> str:
    if isinstance(value, (dict, list)):
        return json.dumps(value, ensure_ascii=False)
    if value is None:
        return ""
    return str(value)


def convert(records: List[Dict[str, Any]], output_path: str) -> None:
    # Verzamel alle kolommen (behoud volgorde)
    headers = list(dict.fromkeys(
        key for record in records for key in record.keys()
    ))
    with open(output_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=headers, extrasaction="ignore")
        writer.writeheader()
        for record in records:
            row = {h: flatten_value(record.get(h)) for h in headers}
            writer.writerow(row)
