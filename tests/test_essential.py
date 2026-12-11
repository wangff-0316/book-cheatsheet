import copy
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from render_essential import render_essential, validate_essential
from validate import validate
from package_agensi import build

class TestEssential(unittest.TestCase):
    def setUp(self):
        self.book = json.loads((ROOT / "examples/demo.json").read_text(encoding="utf-8"))
        self.data = json.loads((ROOT / "examples/essential.demo.json").read_text(encoding="utf-8"))

    def test_valid_and_unchanged(self):
        before = copy.deepcopy(self.book)
        self.assertEqual(validate(self.book), [])
        self.assertEqual(validate_essential(self.book, self.data), [])
        page, md = render_essential(self.book, self.data)
        self.assertEqual(self.book, before)
        self.assertIn("@page{size:A4 portrait", page)
        self.assertIn("AI 应用", page)
        self.assertIn(self.book["scope_note"], md)
        for section in self.data["sections"]:
            for item in section["items"]:
                for kid in item["knowledge_ids"]:
                    self.assertIn(kid, page)
                    self.assertIn(kid, md)

    def test_unknown_id(self):
        self.data["sections"][0]["items"][0]["knowledge_ids"] = ["missing"]
        self.assertTrue(validate_essential(self.book, self.data))

    def test_ai_as_author(self):
        self.book["modules"][0]["items"][0]["kind"] = "application"
        self.assertTrue(validate_essential(self.book, self.data))

    def test_required_sections(self):
        self.data["sections"] = self.data["sections"][:1]
        self.assertTrue(validate_essential(self.book, self.data))

    def test_escape(self):
        self.data["sections"][0]["items"][0]["body"] = "<script>alert(1)</script>"
        page, _ = render_essential(self.book, self.data)
        self.assertIn("&lt;script&gt;", page)
        self.assertNotIn("<script>", page)

    def test_english(self):
        self.book["language"] = "en"
        page, md = render_essential(self.book, self.data)
        self.assertIn("Essential Cheatsheet", page)
        self.assertIn("Source scope", md)

    def test_package_standalone_and_no_overwrite(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            with ZipFile(build(root / "package.zip")) as archive:
                self.assertIn("references/essential.md", archive.namelist())
                script = root / "isolated.py"
                script.write_bytes(archive.read("scripts/render_essential.py"))
            full = root / "cheatsheet.html"
            full.write_text("original", encoding="utf-8")
            subprocess.run([sys.executable, str(script), str(ROOT / "examples/demo.json"),
                            str(ROOT / "examples/essential.demo.json"), "--out", str(root)],
                           check=True, cwd=root, capture_output=True)
            self.assertEqual(full.read_text(encoding="utf-8"), "original")
            self.assertTrue((root / "essential.html").is_file())
            self.assertTrue((root / "essential.md").is_file())

if __name__ == "__main__":
    unittest.main()
