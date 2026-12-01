# Automated watch

Automation finds candidates and changes; a maintainer decides. No workflow edits `data/entries.json` or pushes to
`main`.

| Workflow | Trigger | Output |
| --- | --- | --- |
| WSP watch (`.github/workflows/watch.yml`) | Mondays and Thursdays 03:30 UTC, or manual dispatch | one issue labelled `wsp-watch`, which replaces the previous one; the digest is also on the run page and in the run artifacts |
| Validate curated bibliography (`.github/workflows/validate-bibliography.yml`) | push and pull request | validation, tests and byte-identical rebuilds of every generated view |

An issue is opened only when there is something to decide or a check failed.

## What the watch checks

`scripts/watch.py` reads `config/watch.json` and runs five independent checks. A check that fails is reported at
the top of the digest and the others still run.

1. **arXiv.** The twelve queries of the 2026-12-01 review, over a submission-date window (10 days by default, so each
   paper appears in about three digests). Hits that mention weight-space programming are listed with an abstract
   snippet; other hits are listed by title. A new arXiv id whose title matches a catalogued entry is listed
   separately, because a manuscript or blog may have reached arXiv.
2. **Zenodo.** Records created in the window that mention weight-space programming. Several WSP reports are posted
   only there.
3. **GitHub.** Repositories created in the window that mention weight-space programming. Repositories that name the
   topic in their name or description are listed; README-only matches are folded away, because most are unrelated.
4. **Catalogued arXiv papers.** For every entry with an arXiv id, the latest arXiv record is compared with the record:
   - a version newer than `source_version` (or the version in `evidence.source_url`);
   - a title that no longer matches the catalog;
   - a DOI or journal reference, when the catalog still shows the work as a preprint;
   - a GitHub link in the arXiv comment or abstract, for direct entries, reports and recently catalogued entries that
     have no code link.

   Direct entries that do not record which version was reviewed are listed in a folded section.
5. **Code links.** Every GitHub repository linked from the catalog is requested; a 404 or a redirect is reported.

Records already in the catalog are never listed. Ids are taken from every field of an entry, including evidence
sources and links in the rendered lines.

## Recording a decision

- **Add an item:** edit `data/entries.json` as described in [CONTRIBUTING](../CONTRIBUTING.md). It drops out of the
  next digest.
- **Update an entry:** after re-reading a newer version, update the entry and its `source_version`.
- **Dismiss an item:** add it to `config/watch_reviewed.json` with the date and the reason.
  - A candidate takes `source` (`arxiv`, `zenodo` or `github`) and `id` (arXiv id, Zenodo record id, or
    `owner/repo`).
  - A change to a catalogued paper takes `entry` and `signal` as printed in `watch_report.json`, for example
    `2611.25476v3`, `title:2611.25476v3`, `journal_ref:ICLR 2027` or `code:owner/repo`.

The tests check that every recorded decision names an existing entry, and that no dismissed arXiv candidate has
since been catalogued.

## Running it locally

```bash
python3 scripts/watch.py                       # all checks; writes watch_digest.md and watch_report.json
python3 scripts/watch.py --only arxiv,zenodo   # a subset: arxiv, zenodo, github, revisions, links
python3 scripts/watch.py --days 30 --out-dir /tmp/watch
python3 -m unittest tests.test_watch           # offline tests
```

A full run takes about three minutes, mostly because arXiv asks for one request every three seconds. Set
`GITHUB_TOKEN` to raise the GitHub search limit. The script sends only a project User-Agent, never personal contact
details.

## Choices and limits

- **No automatic additions.** Every entry needs a reading of the source, and direct entries need an evidence record.
  A digest that edited the data would publish unread claims.
- **Keyword queries, not a learned ranker.** The term "weight-space programming" is specific, so the queries are
  precise. The adjacent queries trade precision for recall and are listed by title only.
- **Sources not covered:** alphaXiv manuscripts, LessWrong and personal blogs, and conference accepted-paper lists.
  These still need a manual search in each review, and the GitHub and Zenodo checks catch many of them indirectly.
- **arXiv ids only in the new format** (`YYMM.NNNNN`); older-format ids in the catalog are not revision-checked.
