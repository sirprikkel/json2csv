#!/usr/bin/env python3
"""
json2csv.py — CLI entry point
Gebruik: python json2csv.py input.json output.csv
"""
import argparse
import json
import sys
from detector import detect_and_extract
from converter import convert


def main():
    parser = argparse.ArgumentParser(
        description="Converteer JSON naar CSV"
    )
    parser.add_argument("input", help="Pad naar input JSON-bestand")
    parser.add_argument("output", help="Pad naar output CSV-bestand")
    args = parser.parse_args()

    try:
        with open(args.input, "r", encoding="utf-8") as f:
            data = json.load(f)
    except FileNotFoundError:
        print(f"Fout: bestand '{args.input}' niet gevonden.", file=sys.stderr)
        sys.exit(1)
    except json.JSONDecodeError as e:
        print(f"Fout: ongeldige JSON — {e}", file=sys.stderr)
        sys.exit(1)

    try:
        records = detect_and_extract(data)
    except ValueError as e:
        print(f"Fout: {e}", file=sys.stderr)
        sys.exit(1)

    convert(records, args.output)
    print(f"Klaar: {len(records)} rijen geschreven naar '{args.output}'")


if __name__ == "__main__":
    main()
