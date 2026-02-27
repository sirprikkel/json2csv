import sys; sys.path.insert(0, "..")
import csv, json, os, tempfile, unittest
from converter import convert, flatten_value


class TestFlattenValue(unittest.TestCase):
    def test_flatten_dict(self):
        self.assertEqual(json.loads(flatten_value({"a": 1})), {"a": 1})

    def test_flatten_none(self):
        self.assertEqual(flatten_value(None), "")

    def test_flatten_string(self):
        self.assertEqual(flatten_value("hallo"), "hallo")


class TestConvert(unittest.TestCase):
    def _tmp(self):
        f = tempfile.NamedTemporaryFile(mode="w", suffix=".csv", delete=False)
        f.close()
        return f.name

    def test_basic(self):
        records = [{"naam": "Alice", "leeftijd": 30}, {"naam": "Bob", "leeftijd": 25}]
        path = self._tmp()
        convert(records, path)
        with open(path, newline="", encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
        self.assertEqual(rows[0]["naam"], "Alice")
        self.assertEqual(rows[1]["leeftijd"], "25")
        os.unlink(path)

    def test_missing_fields(self):
        records = [{"a": 1, "b": 2}, {"a": 3}]
        path = self._tmp()
        convert(records, path)
        with open(path, newline="", encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
        self.assertEqual(rows[1]["b"], "")
        os.unlink(path)

    def test_nested_object(self):
        records = [{"naam": "x", "adres": {"straat": "Dorpslaan"}}]
        path = self._tmp()
        convert(records, path)
        with open(path, newline="", encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
        self.assertEqual(json.loads(rows[0]["adres"]), {"straat": "Dorpslaan"})
        os.unlink(path)

if __name__ == "__main__":
    unittest.main()
