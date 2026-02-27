"""
detector.py — Auto-detectie van JSON-structuur voor json2csv
"""
from typing import List, Dict, Any


def detect_and_extract(data: Any) -> List[Dict[str, Any]]:
    if isinstance(data, list):
        records = [r for r in data if isinstance(r, dict)]
        if records:
            return records
        raise ValueError("JSON-array bevat geen objecten.")
    if isinstance(data, dict):
        for value in data.values():
            if isinstance(value, list):
                records = [r for r in value if isinstance(r, dict)]
                if records:
                    return records
        return [data]
    raise ValueError(f"Onverwacht JSON-type: {type(data).__name__}")
