# json2csv

CLI tool om JSON automatisch naar CSV te converteren — geen dependencies, alleen Python 3.

## Installatie

Geen installatie vereist. Alleen Python 3 is nodig.

```bash
git clone <repo-url>
cd json2csv
```

## Gebruik

```bash
python3 json2csv.py input.json output.csv
```

## Gebruiksvoorbeelden

### Array van objecten

`input.json`:
```json
[
  {"naam": "Alice", "leeftijd": 30},
  {"naam": "Bob", "leeftijd": 25}
]
```

```bash
python3 json2csv.py input.json output.csv
# Klaar: 2 rijen → output.csv
```

`output.csv`:
```
naam,leeftijd
Alice,30
Bob,25
```

---

### Genest object (met array als waarde)

`input.json`:
```json
{
  "data": [
    {"naam": "Alice", "stad": "Amsterdam"},
    {"naam": "Bob", "stad": "Rotterdam"}
  ]
}
```

```bash
python3 json2csv.py input.json output.csv
# Klaar: 2 rijen → output.csv
```

`output.csv`:
```
naam,stad
Alice,Amsterdam
Bob,Rotterdam
```

---

### Plat object (enkelvoudig dict)

`input.json`:
```json
{"naam": "Alice", "leeftijd": 30, "stad": "Utrecht"}
```

```bash
python3 json2csv.py input.json output.csv
# Klaar: 1 rijen → output.csv
```

`output.csv`:
```
naam,leeftijd,stad
Alice,30,Utrecht
```

> Geneste objecten of arrays als waarde worden opgeslagen als JSON-string in één cel.

## Tests uitvoeren

```bash
python3 -m unittest discover -s tests -v
```
