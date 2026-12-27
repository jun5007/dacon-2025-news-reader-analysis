import unittest
import pandas as pd
from scripts.article_level_summary import summarize

class ArticleIntegrityTests(unittest.TestCase):
    def setUp(self):
        self.metrics = pd.DataFrame({"article_id":[1,1],"period":["2023-01","2023-02"],"views_total":[2,4]})
        self.contents = pd.DataFrame({"article_id":[1],"category":["demo"],"date":["2023-01-01"]})

    def test_valid_inputs_keep_mean(self):
        category, _, _ = summarize(self.metrics,self.contents)
        self.assertEqual(category.loc["demo","mean"],3)

    def test_duplicate_logical_month_rejected(self):
        extra = self.metrics.iloc[[0]].assign(period="2023-01-15")
        with self.assertRaisesRegex(ValueError,"Duplicate"):
            summarize(pd.concat([self.metrics,extra]),self.contents)

    def test_missing_metadata_rejected(self):
        with self.assertRaisesRegex(ValueError,"unmatched"):
            summarize(self.metrics.assign(article_id=2),self.contents)

    def test_bad_views_rejected(self):
        for value in (float("nan"),float("inf"),-1):
            with self.subTest(value=value), self.assertRaises(ValueError):
                summarize(self.metrics.assign(views_total=value),self.contents)
