import tempfile
import unittest
from pathlib import Path

import nav


class ReadingList(unittest.TestCase):
    def test_catalog(self):
        rows = nav.catalog()
        for lang, filename in [("en", "README.md"), ("zh", "README.zh-CN.md")]:
            doc = (nav.ROOT / filename).read_text(encoding="utf-8")
            for row in rows:
                self.assertIn(f"[{row['name']}]({row['source']})", doc)
                self.assertIn(row[lang], doc)
                if row["resource"]:
                    self.assertIn(row["resource"], doc)

    def test_filter(self):
        rows = nav.catalog()
        hits = list(nav.search(rows, "前沿", "objectnav", 2024))
        self.assertIn("VLFM", {r["name"] for r in hits})
        self.assertTrue(all(int(r["year"]) >= 2024 for r in hits))
        self.assertEqual(list(nav.search(rows, task="unknown")), [])


class Scores(unittest.TestCase):
    def compute(self, data):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "run.csv"
            path.write_text("episode,success,shortest_m,path_m\n" + data, encoding="utf-8")
            return nav.score(path)

    def test_demo(self):
        self.assertEqual(nav.score(nav.ROOT / "demo.csv"), (3, 2 / 3, 0.5))

    def test_cap_and_failure(self):
        self.assertEqual(self.compute("a,1,4,3\nb,0,4,0\n"), (2, 0.5, 0.5))

    def test_all_fail(self):
        self.assertEqual(self.compute("a,0,2,5\n"), (1, 0.0, 0.0))

    def test_invalid_inputs(self):
        for data in ("", "a,1,1,2\na,0,3,4", "a,2,2,3", "a,1,nan,2",
                     "a,0,2,inf", "a,0,1,-1", "a,1,0,1", "a,1,3", ",1,1,1"):
            with self.subTest(data=data), self.assertRaises(ValueError):
                self.compute(data)


if __name__ == "__main__":
    unittest.main()
