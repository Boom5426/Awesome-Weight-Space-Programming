"""Offline smoke tests for the generated research catalog and interactive map."""
from __future__ import annotations

import importlib.util
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("build_site", ROOT / "scripts/build_site.py")
assert SPEC is not None and SPEC.loader is not None
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class ResearchSiteTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.items = json.loads((ROOT / "data/entries.json").read_text(encoding="utf-8"))["entries"]
        cls.config = json.loads((ROOT / "data/navigation.json").read_text(encoding="utf-8"))
        cls.nav, cls.allocation = MODULE.build_navigation(cls.items, cls.config)

    def test_navigation_covers_entries_once(self):
        self.assertEqual(len(self.allocation), len(self.items))
        self.assertEqual(sum(b["count"] for b in self.nav["branches"]), len(self.items))
        self.assertEqual(len({e["id"] for e in self.items}), len(self.items))
        self.assertEqual(len(self.nav["branches"]), 4)
        expected_leaves = {(b["id"], leaf["id"]) for b in self.config["branches"]
                           for leaf in b["leaves"]}
        actual_leaves = {(b["id"], leaf["id"]) for b in self.nav["branches"]
                         for leaf in b["leaves"]}
        self.assertEqual(actual_leaves, expected_leaves)
        self.assertTrue(all(leaf["count"] > 0 for b in self.nav["branches"]
                            for leaf in b["leaves"]))

    def test_research_tracks(self):
        self.assertEqual(self.allocation["weightcode"], "direct.install")
        self.assertEqual(self.allocation["linear-mode-connectivity-and-the-lottery-ticket-hypothesis"],
                         "weight-centric.geometry")
        self.assertEqual(self.allocation["linear-transformers-are-secretly-fast-weight-programmers"],
                         "foundations.fast")
        self.assertEqual(self.allocation["wsp-autoresearch"], "direct.synthesize")

    def test_theta_is_not_counted_as_direct_wsp(self):
        theta = [e for e in self.items if e["id"] == "theta-weight-foundation-model"]
        self.assertEqual(len(theta), 1)
        self.assertEqual(theta[0]["group"], "weight-centric")
        self.assertEqual(theta[0]["section"], "generation")
        for filename in ("README.md", "README_zh.md"):
            with self.subTest(filename=filename):
                source = (ROOT / filename).read_text(encoding="utf-8")
                direct = source.split("<!-- AUTO:START direct -->", 1)[1].split(
                    "<!-- AUTO:END direct -->", 1)[0]
                foundation = source.split("<!-- AUTO:START foundation-models -->", 1)[1].split(
                    "<!-- AUTO:END foundation-models -->", 1)[0]
                self.assertNotIn("Theta: A Foundation Model", direct)
                self.assertEqual(foundation.count("Theta: A Foundation Model"), 1)
                self.assertIn(str(sum(e["group"] == "direct" for e in self.items)), direct)
                self.assertIn("https://github.com/weightspacelabs/theta", foundation)

    @staticmethod
    def _featured_items(source):
        start = source.split('<a id="start-here"></a>', 1)[1].split(
            '<a id="research-papers"></a>', 1)[0]
        rows = re.findall(r"^\\| \\*\\*([^*]+)\\*\\* \\| (.+) \\|$", start, re.M)
        # Only title links, never the nested image/Stars or GitHub badge links.
        links = re.findall(
            r"(?<!!)\\[([^\\[\\]]+)\\]\\((https://[^)\\s]+)\\)",
            "\\n".join(cell for _, cell in rows),
        )
        return start, rows, links

    def test_start_here_links_resolve_to_curated_bibliography(self):
        indexed = {e["url"].rstrip("/"): e for e in self.items
                   if e["group"] not in {"resources", "reports"}}
        expected_ids = {
            "wsp-scope", "wsp-autoresearch", "weightcode", "towerbridge",
            "hypoloop", "weightloop", "weight-coding-recommenders",
            "robot-foundation-model-targeted-repair",
            "theta-weight-foundation-model", "weightbench", "webench", "openwsp",
        }
        markers = {
            "direct": ("<!-- AUTO:START direct -->", "<!-- AUTO:END direct -->"),
            "related": ("<!-- AUTO:START related -->", "<!-- AUTO:END related -->"),
            "weight-centric": (
                "<!-- AUTO:START foundation-models -->",
                "<!-- AUTO:END foundation-models -->",
            ),
        }
        across_languages = []
        for filename, lang, last_heading in (
            ("README.md", "en", "Which benchmarks should we use?"),
            ("README_zh.md", "zh", "有哪些代表性评测基准？"),
        ):
            with self.subTest(filename=filename):
                source = (ROOT / filename).read_text(encoding="utf-8")
                start, rows, links = self._featured_items(source)
                self.assertEqual(len(rows), 7)
                self.assertEqual(rows[-1][0], last_heading)
                self.assertNotIn("[AWE-bench]", start)
                self.assertEqual(
                    [name for name, _ in re.findall(
                        r"\\[([^\\[\\]]+)\\]\\((https://arxiv.org/abs/[^)]+)\\)",
                        rows[-1][1],
                    )],
                    ["WeightBench", "WEBench", "OpenWSP"],
                )
                # Each featured citation must map to exactly one canonical record
                # which is actually rendered in the appropriate bibliography.
                ids, urls = set(), []
                for label, url in links:
                    key = url.rstrip("/")
                    self.assertIn(key, indexed, f"Unindexed Start Here citation: {label} {url}")
                    entry = indexed[key]
                    self.assertIn(entry["group"], markers, f"{label} has no bibliography section")
                    ids.add(entry["id"])
                    urls.append(url)
                    begin, end = markers[entry["group"]]
                    section = source.split(begin, 1)[1].split(end, 1)[0]
                    self.assertIn(
                        entry["render_" + lang], section,
                        f"Missing bibliographic entry for {label} in {filename}",
                    )
                self.assertEqual(len(links), len(expected_ids))
                self.assertSetEqual(ids, expected_ids)
                across_languages.append(urls)
        self.assertEqual(across_languages[0], across_languages[1],
                         "English and Chinese featured citations are inconsistent")

    def test_start_here_has_live_stars_only_for_verified_repos(self):
        indexed = {e["url"].rstrip("/"): e for e in self.items}
        for filename in ("README.md", "README_zh.md"):
            with self.subTest(filename=filename):
                source = (ROOT / filename).read_text(encoding="utf-8")
                start, _, links = self._featured_items(source)
                expected = set()
                for _, url in links:
                    entry = indexed[url.rstrip("/")]
                    expected.update(re.findall(
                        r"\\[\\[code\\]\\]\\(https://github.com/([^)]+)\\)",
                        entry["render_en"],
                    ))
                actual = re.findall(
                    r"https://img\\.shields\\.io/github/stars/(.+?)\\.svg", start
                )
                self.assertEqual(len(actual), len(expected))
                self.assertSetEqual(set(actual), expected)
                for repo in expected:
                    self.assertIn("](https://github.com/" + repo + ")", start)
                self.assertNotIn("img.shields.io/github/stars/TowerBridge", start)

    def test_generated_html_is_current(self):
        for path, expected in MODULE.render().items():
            with self.subTest(path=path):
                self.assertEqual((ROOT / path).read_text(encoding="utf-8"), expected)
        self.assertEqual((ROOT / "index.html").read_bytes(), (ROOT / "docs/index.html").read_bytes())
        self.assertEqual((ROOT / "landscape.html").read_bytes(), (ROOT / "docs/landscape.html").read_bytes())

    def test_catalog_json_and_accessibility(self):
        html = (ROOT / "index.html").read_text(encoding="utf-8")
        match = re.search(r"const PAPERS=(\[.*?\]);\s*const NAV=", html, re.S)
        self.assertIsNotNone(match)
        papers = json.loads(match.group(1))
        self.assertEqual(len(papers), len(self.items))
        self.assertEqual({e["id"] for e in papers}, {e["id"] for e in self.items})
        self.assertTrue(all(p["url"].startswith("https://") for p in papers))
        self.assertIn('aria-label="Search papers"', html)
        self.assertIn('id="review"', html)
        self.assertIn("Research Landscape", html)

    def test_map_has_deep_links_and_controls(self):
        html = (ROOT / "landscape.html").read_text(encoding="utf-8")
        self.assertIn("const MAP=", html)
        for fragment in ("Zoom out", "Zoom in", "fit", "leaf.id", "URLSearchParams",
                         "pointermove", "weight-space"):
            self.assertIn(fragment.lower(), html.lower())

    def test_readme_has_concise_start_here_without_updates(self):
        for file in ("README.md", "README_zh.md"):
            with self.subTest(file=file):
                text = (ROOT / file).read_text(encoding="utf-8")
                start = text.split('<a id="start-here"></a>', 1)[1].split(
                    '<a id="research-papers"></a>', 1)[0]
                self.assertEqual(sum(line.startswith("| **") for line in start.splitlines()), 7)
                # Badge image URLs are long source text but visually render as tiny
                # counters. Measure the readable content instead of raw Markdown.
                visible_start = re.sub(r'\[!\[[^]]+\]\([^)]+\)\]\([^)]+\)', '', start)
                self.assertLess(len(visible_start), 1900)
                self.assertNotIn('id="latest-updates"', text)
                self.assertNotIn('<!-- AUTO:START updates -->', text)
                self.assertIn('Theta', start)


if __name__ == "__main__":
    unittest.main()
