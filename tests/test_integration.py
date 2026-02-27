import csv
import json
import os
import subprocess
import sys
import tempfile
import unittest

# Project root is one level up from tests/
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class TestIntegration(unittest.TestCase):
    def setUp(self):
        self.tmpdir = tempfile.mkdtemp()

    def _json_file(self, data, filename="input.json"):
        path = os.path.join(self.tmpdir, filename)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f)
        return path

    def _output_path(self):
        return os.path.join(self.tmpdir, "output.csv")

    def _run(self, input_path, output_path):
        return subprocess.run(
            [sys.executable, "json2csv.py", input_path, output_path],
            capture_output=True,
            text=True,
            cwd=PROJECT_ROOT,
        )

    def test_array_json(self):
        """Array JSON → correcte CSV output"""
        data = [{"naam": "Alice", "leeftijd": 30}, {"naam": "Bob", "leeftijd": 25}]
        input_path = self._json_file(data)
        output_path = self._output_path()

        result = self._run(input_path, output_path)

        self.assertEqual(result.returncode, 0)
        self.assertIn("Klaar:", result.stdout)
        self.assertIn("2", result.stdout)

        with open(output_path, newline="", encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
        self.assertEqual(len(rows), 2)
        self.assertEqual(rows[0]["naam"], "Alice")
        self.assertEqual(rows[0]["leeftijd"], "30")
        self.assertEqual(rows[1]["naam"], "Bob")
        self.assertEqual(rows[1]["leeftijd"], "25")

    def test_dict_met_nested_list(self):
        """Dict met nested list → correcte CSV"""
        data = {
            "gebruikers": [
                {"naam": "Alice", "leeftijd": 30},
                {"naam": "Bob", "leeftijd": 25},
            ]
        }
        input_path = self._json_file(data)
        output_path = self._output_path()

        result = self._run(input_path, output_path)

        self.assertEqual(result.returncode, 0)
        with open(output_path, newline="", encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
        self.assertEqual(len(rows), 2)
        self.assertEqual(rows[0]["naam"], "Alice")
        self.assertEqual(rows[1]["naam"], "Bob")

    def test_plat_dict(self):
        """Plat dict → correcte CSV"""
        data = {"naam": "Alice", "leeftijd": 30, "stad": "Amsterdam"}
        input_path = self._json_file(data)
        output_path = self._output_path()

        result = self._run(input_path, output_path)

        self.assertEqual(result.returncode, 0)
        with open(output_path, newline="", encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["naam"], "Alice")
        self.assertEqual(rows[0]["leeftijd"], "30")
        self.assertEqual(rows[0]["stad"], "Amsterdam")

    def test_onbestaand_bestand_exit_code_1(self):
        """Onbestaand bestand → exit code 1"""
        result = self._run("/nonexistent/path/does_not_exist.json", self._output_path())

        self.assertEqual(result.returncode, 1)
        self.assertIn("Fout", result.stderr)

    def test_ongeldige_json_exit_code_1(self):
        """Ongeldige JSON → exit code 1"""
        bad_path = os.path.join(self.tmpdir, "bad.json")
        with open(bad_path, "w", encoding="utf-8") as f:
            f.write("dit is geen geldige json { [ }")

        result = self._run(bad_path, self._output_path())

        self.assertEqual(result.returncode, 1)
        self.assertIn("Fout", result.stderr)


if __name__ == "__main__":
    unittest.main()
