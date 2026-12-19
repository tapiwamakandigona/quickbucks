"""Dependency-free checks for the deliberately non-interactive recovery page."""
import json
from html.parser import HTMLParser
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class Page(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.tags = []
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        self.tags.append((tag, dict(attrs)))


class RecoverySiteTest(unittest.TestCase):
    def setUp(self):
        self.html = (ROOT / "site/index.html").read_text()
        self.page = Page(self.html)
        self.config = json.loads((ROOT / "vercel.json").read_text())

    def test_no_data_collection_or_backend(self):
        self.assertFalse({"script", "form", "input", "iframe", "object"} &
                         {tag for tag, _ in self.page.tags})
        for tag, attrs in self.page.tags:
            for key in ("src", "href"):
                url = attrs.get(key, "")
                if url.startswith("https:"):
                    self.assertTrue(url.startswith(
                        "https://github.com/tapiwamakandigona/quickbucks"))
        self.assertIn("form-action 'none'", str(self.config))

    def test_help_and_anchors(self):
        ids = {attrs["id"] for _, attrs in self.page.tags if "id" in attrs}
        for _, attrs in self.page.tags:
            href = attrs.get("href", "")
            if href.startswith("#"):
                self.assertIn(href[1:], ids)
        for text in ("Do not uninstall", "Back up my records",
                     "Restore from a backup", "replaces all records",
                     "not a restorable backup", "cannot recreate the ledger"):
            self.assertIn(text, self.html)
        self.assertEqual(sum(tag == "h1" for tag, _ in self.page.tags), 1)

    def test_static_deployment(self):
        self.assertIsNone(self.config["framework"])
        self.assertEqual(self.config["buildCommand"], "")
        self.assertEqual(self.config["installCommand"], "")
        self.assertEqual(self.config["outputDirectory"], "site")
        self.assertTrue((ROOT / "site/styles.css").is_file())
        self.assertEqual(self.config["rewrites"][0]["destination"], "/index.html")
        self.assertIn("styles", self.config["rewrites"][0]["source"])


if __name__ == "__main__":
    unittest.main()
