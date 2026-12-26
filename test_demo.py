"""Scenario checks plus a repeatability and input preservation check for each case."""
import copy
import unittest
from demo import cases, evaluate


class TestWhaleIntelligence(unittest.TestCase):
    def test_cases(self):
        for item in cases():
            with self.subTest(scenario=item["title"]):
                source = copy.deepcopy(item["input"])
                result, rows = evaluate(**source)
                self.assertEqual(result, item["expected"])
                self.assertEqual(source, item["input"])
                self.assertEqual((result, rows), evaluate(**source))
                self.assertTrue(rows)
                for key, value, flag in rows:
                    self.assertTrue(key)
                    self.assertIsInstance(value, str)
                    self.assertIsInstance(flag, bool)


if __name__ == "__main__":
    unittest.main()
