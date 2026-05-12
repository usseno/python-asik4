from os import name
import unittest
from analytics.analyser import CountryAnalyser


class TestAnalyser(unittest.TestCase):

    def setUp(self):
        self.sample = [
            {"GPA": "3.8", "country": "USA"},
            {"GPA": "2.5", "country": "India"},
            {"GPA": "3.9", "country": "USA"},
            {"GPA": "1.8", "country": "Canada"},
            {"GPA": "3.5", "country": "India"}
        ]

    def test_result_is_not_empty(self):
        analyser = CountryAnalyser(self.sample)
        analyser.analyse()
        self.assertNotEqual(analyser.result, {})

    def test_total_students(self):
        analyser = CountryAnalyser(self.sample)
        analyser.analyse()
        self.assertEqual(analyser.result["total_students"], 5)

    def test_result_has_required_keys(self):
        analyser = CountryAnalyser(self.sample)
        analyser.analyse()
        self.assertIn("total_countries", analyser.result)
        self.assertIn("top_3", analyser.result)
        self.assertIn("all_countries", analyser.result)

    def test_analyse_twice(self):
        analyser = CountryAnalyser(self.sample)
        analyser.analyse()
        result1 = analyser.result.copy()
        analyser.analyse()
        self.assertEqual(analyser.result, result1)


if name == "__main__":
    unittest.main()