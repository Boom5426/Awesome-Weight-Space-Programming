"""Offline tests for scripts/watch.py: identifiers, version pins, suppression and the digest. No network access."""
from __future__ import annotations

import importlib.util
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("watch", ROOT / "scripts/watch.py")
assert SPEC is not None and SPEC.loader is not None
W = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(W)

PAPER = "https://arxiv.org/abs/2611.00001"


def entry(**fields) -> dict:
    base = {"id": "x", "group": "direct", "section": "direct", "title": "X", "url": PAPER, "year": 2026,
            "render_en": f"- **[X]** `[Tag]` A Real Title (**arXiv preprint 2026**) [[paper]({PAPER})]",
            "render_zh": ""}
    return {**base, **fields}


def arxiv_row(aid: str, version: int = 1, title: str = "A Real Title", **fields) -> dict:
    row = {"arxiv": aid, "version": version, "title": title, "abstract": "", "published": "2026-11-30",
           "updated": "2026-11-30", "doi": None, "journal_ref": None, "comment": "",
           "url": f"https://arxiv.org/abs/{aid}"}
    return {**row, **fields}


class CatalogTest(unittest.TestCase):
    def test_identifiers_come_from_every_field(self):
        e = entry(evidence={"source_url": "https://arxiv.org/abs/2611.00002v3"},
                  render_en=entry()["render_en"] + " [[code](https://github.com/Owner/Repo/tree/main/sub)]"
                  " ![GitHub stars](https://img.shields.io/github/stars/Owner/Repo.svg)"
                  " [[report](https://doi.org/10.5281/zenodo.123)]")
        catalog = W.Catalog([e])
        self.assertEqual(catalog.arxiv, {"2611.00001", "2611.00002"})
        self.assertEqual(catalog.repos, {"owner/repo"})
        self.assertEqual(catalog.zenodo, {"123"})

    def test_pinned_version(self):
        both = entry(source_version="2611.00001v2", evidence={"source_url": PAPER + "v1"})
        self.assertEqual(W.pinned_version(both), 2)
        self.assertEqual(W.pinned_version(entry(evidence={"source_url": PAPER + "v3"})), 3)
        self.assertIsNone(W.pinned_version(entry(evidence={"source_url": PAPER})))


class RevisionTest(unittest.TestCase):
    def setUp(self):
        self.pinned = entry(id="pinned", source_version="2611.00001v1")
        self.unpinned = entry(id="unpinned", url="https://arxiv.org/abs/2611.00003",
                              render_en="- **[U]** `[Tag]` Other Title (**arXiv preprint 2026**)")
        self.catalog = W.Catalog([self.pinned, self.unpinned])
        self.latest = {
            "2611.00001": arxiv_row("2611.00001", 2, "A Completely Different Name",
                                    comment="Code: https://github.com/a/b", journal_ref="ICLR 2027"),
            "2611.00003": arxiv_row("2611.00003", 4, "Other Title"),
        }

    def test_changes_are_found(self):
        found, suppressed = W.screen_revisions(self.catalog, self.latest, W.Reviewed({}), 0.9)
        self.assertEqual([r["entry"] for r in found["newer"]], ["pinned"])
        self.assertEqual(found["newer"][0]["pinned"], "2611.00001v1")
        self.assertEqual([r["entry"] for r in found["retitled"]], ["pinned"])
        self.assertEqual([r["value"] for r in found["publication"]], ["ICLR 2027"])
        self.assertEqual([r["repo"] for r in found["code"]], ["a/b"])
        self.assertEqual(found["unpinned"], [{"entry": "unpinned", "latest": "2611.00003v4", "updated": "2026-11-30"}])
        self.assertEqual(suppressed, 0)

    def test_reviewed_signals_are_suppressed(self):
        reviewed = W.Reviewed({"signals": [{"entry": "pinned", "signal": "2611.00001v2"},
                                           {"entry": "pinned", "signal": "journal_ref:ICLR 2027"}]})
        found, suppressed = W.screen_revisions(self.catalog, self.latest, reviewed, 0.9)
        self.assertEqual(found["newer"], [])
        self.assertEqual(found["publication"], [])
        self.assertEqual(len(found["retitled"]), 1)
        self.assertEqual(suppressed, 2)

    def test_no_publication_hint_when_the_catalog_shows_a_venue(self):
        e = entry(render_en=f"- **[X]** `[Tag]` A Real Title (**ICLR 2019**) [[paper]({PAPER})]")
        found, _ = W.screen_revisions(W.Catalog([e]), {"2611.00001": arxiv_row("2611.00001", journal_ref="ICLR 2019")},
                                      W.Reviewed({}), 0.9)
        self.assertEqual(found["publication"], [])

    def test_code_hints_skip_older_related_entries(self):
        older = entry(group="related", section="weight-foundations")
        recent = entry(group="related", section="weight-foundations", cataloged_on="2026-12-01")
        row = {"2611.00001": arxiv_row("2611.00001", comment="https://github.com/a/b")}
        self.assertEqual(W.screen_revisions(W.Catalog([older]), row, W.Reviewed({}), 0.9)[0]["code"], [])
        self.assertEqual(len(W.screen_revisions(W.Catalog([recent]), row, W.Reviewed({}), 0.9)[0]["code"]), 1)


class CandidateTest(unittest.TestCase):
    def test_arxiv_tiers_title_matches_and_suppression(self):
        manuscript = entry(id="manuscript", url="https://www.alphaxiv.org/abs/x",
                           render_en="- **[M]** `[Tag]` Known Manuscript Title Here (**Manuscript 2026**)")
        catalog = W.Catalog([entry(), manuscript])
        found = {
            "2611.00001": arxiv_row("2611.00001", title="Already catalogued"),
            "2611.00010": arxiv_row("2611.00010", title="On Weight-Space Programming"),
            "2611.00011": arxiv_row("2611.00011", title="Fast weights revisited"),
            "2611.00012": arxiv_row("2611.00012", title="Known Manuscript Title Here"),
            "2611.00013": arxiv_row("2611.00013", title="Weight space programming, already reviewed"),
        }
        reviewed = W.Reviewed({"candidates": [{"source": "arxiv", "id": "2611.00013"}]})
        cfg = {"core_pattern": "weight[- ]space programm", "title_match_similarity": 0.9}
        out, suppressed = W.screen_arxiv(found, catalog, reviewed, cfg)
        self.assertEqual([r["arxiv"] for r in out["core"]], ["2611.00010"])
        self.assertEqual([r["arxiv"] for r in out["adjacent"]], ["2611.00011"])
        self.assertEqual([(r["arxiv"], r["entry"]) for r in out["title_matches"]], [("2611.00012", "manuscript")])
        self.assertEqual(suppressed, 1)

    def test_github_repositories_are_split_by_where_they_name_the_topic(self):
        rows = [{"repo": "a/WSP-lab", "description": "", "stars": 1, "created": "2026-11-30", "url": "u"},
                {"repo": "b/agents", "description": "GUI agents", "stars": 9, "created": "2026-11-30", "url": "u"},
                {"repo": "Owner/Repo", "description": "weight-space programming", "stars": 5, "created": "", "url": "u"},
                {"repo": "c/weight_space_kit", "description": "", "stars": 0, "created": "", "url": "u"}]
        catalog = W.Catalog([entry(render_en="[[code](https://github.com/owner/repo)]")])
        reviewed = W.Reviewed({"candidates": [{"source": "github", "id": "C/Weight_Space_Kit"}]})
        out, suppressed = W.screen_github(rows, catalog, reviewed, {"github_name_pattern": r"weight[-_ ]?space|\bwsp\b"})
        self.assertEqual([r["repo"] for r in out["named"]], ["a/WSP-lab"])
        self.assertEqual([r["repo"] for r in out["readme_only"]], ["b/agents"])
        self.assertEqual(suppressed, 1)


class DigestTest(unittest.TestCase):
    def report(self, **fields) -> dict:
        base = {"generated": "2026-12-01", "window": ["2026-11-21", "2026-12-01"], "warnings": [], "failed": [],
                "suppressed": 0, "github_max_listed": 25}
        return {**base, **fields}

    def test_external_text_cannot_mention_users_or_break_lists(self):
        repo = {"repo": "a/b", "url": "https://github.com/a/b", "stars": 3, "created": "2026-11-30",
                "description": "by @someone, see #12 | x"}
        body = W.render(self.report(warnings=["Zenodo search: HTTP 400"], github={"named": [repo], "readme_only": []}))
        self.assertIn("[!WARNING]", body)
        self.assertNotIn("@someone", body)
        self.assertNotIn("#12", body)
        self.assertNotIn("| x", body)

    def test_actionable(self):
        quiet = self.report(github={"named": [], "readme_only": [{"repo": "c/d"}]},
                            revisions={"newer": [], "retitled": [], "publication": [], "code": [], "unpinned": [{}]},
                            links={"checked": 3, "problems": []})
        self.assertFalse(W.actionable(quiet))
        self.assertTrue(W.actionable({**quiet, "warnings": ["arXiv search: timeout"]}))
        self.assertTrue(W.actionable({**quiet, "links": {"checked": 3, "problems": [{"repo": "a/b"}]}}))


class RepositoryConfigTest(unittest.TestCase):
    def test_config_and_decisions_are_consistent(self):
        cfg = json.loads((ROOT / "config/watch.json").read_text(encoding="utf-8"))
        for key in ("core_pattern", "github_name_pattern"):
            re.compile(cfg[key])
        self.assertTrue(cfg["arxiv_queries"] and cfg["github_queries"] and cfg["zenodo_query"])
        reviewed = json.loads((ROOT / "config/watch_reviewed.json").read_text(encoding="utf-8"))
        entries = json.loads((ROOT / "data/entries.json").read_text(encoding="utf-8"))["entries"]
        catalog = W.Catalog(entries)
        ids = {e["id"] for e in entries}
        for c in reviewed["candidates"]:
            self.assertIn(c["source"], {"arxiv", "zenodo", "github"})
            self.assertTrue(c["reason"] and c["reviewed_at"])
            if c["source"] == "arxiv":
                self.assertNotIn(c["id"], catalog.arxiv, "a reviewed candidate is now catalogued; drop the decision")
        for s in reviewed["signals"]:
            self.assertIn(s["entry"], ids)
            self.assertTrue(s["reason"] and s["reviewed_at"])


if __name__ == "__main__":
    unittest.main()
