import sys; sys.path.insert(0, "..")
import unittest
from detector import detect_and_extract


class TestDetector(unittest.TestCase):
    def test_root_array(self):
        data = [{"a": 1}, {"a": 2}]
        self.assertEqual(detect_and_extract(data), [{"a": 1}, {"a": 2}])

    def test_nested_object_with_array(self):
        data = {"meta": "x", "data": [{"a": 1}]}
        self.assertEqual(detect_and_extract(data), [{"a": 1}])

    def test_flat_object(self):
        data = {"a": 1, "b": 2}
        self.assertEqual(detect_and_extract(data), [{"a": 1, "b": 2}])

    def test_empty_array_raises(self):
        with self.assertRaises(ValueError):
            detect_and_extract([])

    def test_non_dict_array_raises(self):
        with self.assertRaises(ValueError):
            detect_and_extract([1, 2, 3])

    def test_scalar_root_raises(self):
        with self.assertRaises(ValueError):
            detect_and_extract("hello")
        with self.assertRaises(ValueError):
            detect_and_extract(42)
        with self.assertRaises(ValueError):
            detect_and_extract(None)

if __name__ == "__main__":
    unittest.main()
