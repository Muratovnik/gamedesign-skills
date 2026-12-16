import sys
import unittest
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import check


class CopilotDistribution(unittest.TestCase):
    def test_each_skill_works_without_its_siblings(self):
        skills = list((ROOT / "skills").iterdir())
        self.assertEqual(len(skills), 7)
        for skill in skills:
            with self.subTest(skill=skill.name):
                self.assertEqual(list(skill.rglob("SKILL.md")), [skill / "SKILL.md"])
                documents = list(skill.rglob("*.md"))
                self.assertGreater(len(documents), 1)
                for doc in documents:
                    for href in check.document(doc.read_text(encoding="utf-8"))[0]:
                        url = urlsplit(href)
                        if url.scheme or url.netloc or not url.path:
                            continue
                        target = (doc.parent / unquote(url.path)).resolve()
                        self.assertTrue(target.is_relative_to(skill) and target.is_file(),
                                        f"{doc}: {href}")
