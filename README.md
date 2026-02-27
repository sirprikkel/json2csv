# json2csv 🔬

CLI tool om JSON automatisch naar CSV te converteren.

## Gebruik

```bash
python json2csv.py input.json output.csv
```

## Voorbeelden

**Array van objecten:**
```json
[{"naam": "Alice", "leeftijd": 30}, {"naam": "Bob", "leeftijd": 25}]
```

**Genest object:**
```json
{"data": [{"naam": "Alice"}, {"naam": "Bob"}]}
```

**Plat object:**
```json
{"naam": "Alice", "leeftijd": 30}
```

Geneste objecten worden opgeslagen als JSON-string in één cel.

## Tests

```bash
python -m pytest tests/ -v
```
