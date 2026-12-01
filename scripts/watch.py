#!/usr/bin/env python3
"""Watch for new WSP work and for changes to catalogued papers. It writes a digest; it never edits data/.

Checks:
1. New candidates: arXiv (config/watch.json queries over a submission-date window), Zenodo records created in the
   window, and GitHub repositories created in the window. Records already in data/entries.json, and candidates a
   maintainer has decided in config/watch_reviewed.json, are dropped. A new arXiv id whose title matches a
   catalogued entry is listed separately (for example a manuscript that has reached arXiv).
2. Catalogued arXiv papers: a version newer than the pinned one, a title that no longer matches, a DOI or
   journal reference (a possible formal publication), and a GitHub link in the arXiv comment or abstract of an
   entry that has no code link.
3. Code links: GitHub repositories linked from entries that now return 404 or redirect elsewhere.

Outputs: watch_digest.md (the issue body) and watch_report.json, in --out-dir.
"""
from __future__ import annotations

import argparse
import datetime as dt
import difflib
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ENTRIES = ROOT / "data" / "entries.json"
CONFIG = ROOT / "config" / "watch.json"
REVIEWED = ROOT / "config" / "watch_reviewed.json"
REPO_URL = "https://github.com/Boom5426/Awesome-Weight-Space-Programming"
HEADERS = {"User-Agent": f"Awesome-Weight-Space-Programming-watch/1.0 (+{REPO_URL})"}
ARXIV_API = "https://export.arxiv.org/api/query"
ZENODO_API = "https://zenodo.org/api/records"
GITHUB_SEARCH = "https://api.github.com/search/repositories"
ATOM = "{http://www.w3.org/2005/Atom}"
ARXIV_NS = "{http://arxiv.org/schemas/atom}"
ARXIV_ID = re.compile(r"arxiv\.org/(?:abs|pdf|html)/(\d{4}\.\d{4,5})(v\d+)?", re.I)
ARXIV_VERSION = re.compile(r"^(\d{4}\.\d{4,5})v(\d+)$")
GITHUB_REPO = re.compile(r"github\.com/([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+)", re.I)
ZENODO_ID = re.compile(r"zenodo\.org/records?/(\d+)|10\.5281/zenodo\.(\d+)", re.I)
RESERVED_OWNERS = {"orgs", "topics", "features", "sponsors", "settings", "marketplace", "apps", "about"}
RENDER_TITLE = re.compile(r"^- \*\*\[[^\]]+\]\*\*(?: `\[[^\]]*\]`)* (.+?) ?\(\*\*")
LINKED_TITLE = re.compile(r"^- \*\*\[([^\]]+)\]\(")
VENUE_IN_RENDER = re.compile(r"\(\*\*([^*]+)\*\*\)")
PREPRINT_VENUE = re.compile(r"arxiv|preprint|manuscript|^$", re.I)
ISSUE_LIMIT = 60000  # GitHub caps issue bodies at 65,536 characters
SOURCES = ("arxiv", "zenodo", "github", "revisions", "links")


# ----------------------------------------------------------------------------------------------- network helpers

def request(url: str, headers: dict | None = None, method: str = "GET", retries: int = 4) -> tuple[int, str, dict]:
    """Return (status, body, headers). Backs off on 429 and transient 5xx; never follows redirects for HEAD."""
    merged = {**HEADERS, **(headers or {})}
    opener = urllib.request.build_opener(NoRedirect) if method == "HEAD" else urllib.request.build_opener()
    for attempt in range(retries + 1):
        req = urllib.request.Request(url, headers=merged, method=method)
        try:
            with opener.open(req, timeout=60) as resp:
                return resp.status, resp.read().decode("utf-8", "replace"), dict(resp.headers)
        except urllib.error.HTTPError as exc:
            if exc.code not in (429, 500, 502, 503, 504) or attempt == retries:
                return exc.code, "", dict(exc.headers or {})
            retry_after = (exc.headers or {}).get("Retry-After", "")
            exc.close()
        time.sleep(min(int(retry_after), 120) if retry_after.isdigit() else 2 ** attempt * 2)
    raise RuntimeError("unreachable")


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):  # noqa: D401 - urllib hook
        return None


def get_text(url: str, headers: dict | None = None) -> str:
    status, body, _ = request(url, headers)
    if status != 200:
        raise RuntimeError(f"HTTP {status} for {url}")
    return body


# ----------------------------------------------------------------------------------------------- catalog index

def norm(text: str) -> str:
    return re.sub(r"[^a-z0-9]", "", (text or "").lower())


def similarity(a: str, b: str) -> float:
    return difflib.SequenceMatcher(None, norm(a), norm(b)).ratio()


def repos_in(text: str) -> set[str]:
    out = set()
    for owner, repo in GITHUB_REPO.findall(text or ""):
        repo = re.sub(r"\.git$", "", repo).rstrip(".")
        if owner.lower() not in RESERVED_OWNERS and repo:
            out.add(f"{owner}/{repo}".lower())
    return out


def zenodo_ids_in(text: str) -> set[str]:
    return {a or b for a, b in ZENODO_ID.findall(text or "")}


def entry_arxiv(entry: dict) -> str | None:
    """The entry's primary arXiv id: from its URL, else from its evidence source."""
    for url in (entry.get("url"), (entry.get("evidence") or {}).get("source_url")):
        match = ARXIV_ID.search(url or "")
        if match:
            return match.group(1)
    return None


def pinned_version(entry: dict) -> int | None:
    """The arXiv version the record was reviewed against, if the record states one."""
    match = ARXIV_VERSION.match(entry.get("source_version") or "")
    if match:
        return int(match.group(2))
    match = ARXIV_ID.search((entry.get("evidence") or {}).get("source_url") or "")
    return int(match.group(2)[1:]) if match and match.group(2) else None


def entry_venue(entry: dict) -> str:
    """The venue the catalog shows: venue_en, else the bold venue in the rendered line, else empty."""
    if entry.get("venue_en"):
        return entry["venue_en"]
    match = VENUE_IN_RENDER.search(entry.get("render_en") or "")
    return match.group(1) if match else ""


def entry_titles(entry: dict) -> list[str]:
    titles = [entry.get("paper_title") or "", entry.get("title") or ""]
    render = entry.get("render_en") or ""
    for pattern in (RENDER_TITLE, LINKED_TITLE):
        match = pattern.search(render)
        if match:
            titles.append(match.group(1))
    return [t for t in titles if t]


class Catalog:
    """Identifiers already in data/entries.json."""

    def __init__(self, entries: list[dict]):
        self.entries = entries
        self.arxiv: set[str] = set()
        self.repos: set[str] = set()
        self.zenodo: set[str] = set()
        self.titles: dict[str, str] = {}
        for e in entries:
            blob = json.dumps(e, ensure_ascii=False)
            self.arxiv |= {m[0] for m in ARXIV_ID.findall(blob)}
            self.repos |= repos_in(blob)
            self.zenodo |= zenodo_ids_in(blob)
            for title in entry_titles(e):
                self.titles.setdefault(norm(title), e["id"])

    def title_match(self, title: str, cutoff: float) -> str | None:
        key = norm(title)
        if key in self.titles:
            return self.titles[key]
        close = difflib.get_close_matches(key, list(self.titles), n=1, cutoff=cutoff)
        return self.titles[close[0]] if close else None


class Reviewed:
    """Decisions recorded in config/watch_reviewed.json."""

    def __init__(self, data: dict):
        self.candidates = {(c["source"], str(c["id"]).lower()) for c in data.get("candidates", [])}
        self.signals = {(s["entry"], s["signal"]) for s in data.get("signals", [])}

    def candidate(self, source: str, ident: str) -> bool:
        return (source, ident.lower()) in self.candidates

    def signal(self, entry_id: str, signal: str) -> bool:
        return (entry_id, signal) in self.signals


# ----------------------------------------------------------------------------------------------- sources

def parse_arxiv_feed(xml_text: str) -> list[dict]:
    out = []
    for e in ET.fromstring(xml_text).findall(f"{ATOM}entry"):
        match = ARXIV_ID.search(e.findtext(f"{ATOM}id") or "")
        if not match:
            continue
        out.append({
            "arxiv": match.group(1), "version": int((match.group(2) or "v1")[1:]),
            "title": " ".join((e.findtext(f"{ATOM}title") or "").split()),
            "abstract": " ".join((e.findtext(f"{ATOM}summary") or "").split()),
            "published": (e.findtext(f"{ATOM}published") or "")[:10],
            "updated": (e.findtext(f"{ATOM}updated") or "")[:10],
            "doi": e.findtext(f"{ARXIV_NS}doi"), "journal_ref": e.findtext(f"{ARXIV_NS}journal_ref"),
            "comment": " ".join((e.findtext(f"{ARXIV_NS}comment") or "").split()),
            "url": f"https://arxiv.org/abs/{match.group(1)}",
        })
    return out


def fetch_arxiv_window(queries: list[str], start: dt.date, end: dt.date) -> dict[str, dict]:
    """arXiv records submitted in [start, end] matching any query; arXiv asks for one request every 3 seconds."""
    span = f"submittedDate:[{start:%Y%m%d}0000 TO {end:%Y%m%d}2359]"
    found: dict[str, dict] = {}
    for i, query in enumerate(queries):
        for offset in range(0, 1000, 100):
            if i or offset:
                time.sleep(3)
            params = {"search_query": f"({query}) AND {span}", "start": offset, "max_results": 100,
                      "sortBy": "submittedDate", "sortOrder": "descending"}
            rows = parse_arxiv_feed(get_text(f"{ARXIV_API}?{urllib.parse.urlencode(params)}"))
            for row in rows:
                found.setdefault(row["arxiv"], {**row, "queries": []})["queries"].append(query)
            if len(rows) < 100:
                break
    return found


def fetch_arxiv_ids(ids: list[str]) -> dict[str, dict]:
    out: dict[str, dict] = {}
    for start in range(0, len(ids), 100):
        if start:
            time.sleep(3)
        params = {"id_list": ",".join(ids[start:start + 100]), "max_results": 100}
        for row in parse_arxiv_feed(get_text(f"{ARXIV_API}?{urllib.parse.urlencode(params)}")):
            out[row["arxiv"]] = row
    return out


def fetch_zenodo(query: str, start: dt.date) -> list[dict]:
    """Zenodo records created since start, newest first. Anonymous requests return at most 25 per page."""
    out = []
    for page in range(1, 21):
        if page > 1:
            time.sleep(1)
        params = {"q": query, "sort": "newest", "size": 25, "page": page}
        hits = json.loads(get_text(f"{ZENODO_API}?{urllib.parse.urlencode(params)}")).get("hits", {}).get("hits", [])
        for hit in hits:
            created = (hit.get("created") or "")[:10]
            if created < start.isoformat():
                continue
            meta = hit.get("metadata") or {}
            out.append({"id": str(hit.get("id")), "concept": str(hit.get("conceptrecid") or ""),
                        "title": " ".join((meta.get("title") or "").split()), "created": created,
                        "type": (meta.get("resource_type") or {}).get("title") or "",
                        "doi": hit.get("doi") or "", "url": (hit.get("links") or {}).get("self_html") or ""})
        if len(hits) < 25 or any((h.get("created") or "")[:10] < start.isoformat() for h in hits):
            return out
    raise RuntimeError("more than 500 Zenodo records in the window; narrow the query")


def fetch_github(queries: list[str], start: dt.date) -> list[dict]:
    headers = {"Accept": "application/vnd.github+json"}
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    found: dict[str, dict] = {}
    for i, query in enumerate(queries):
        if i:
            time.sleep(7)  # unauthenticated search allows 10 requests a minute
        params = {"q": f"{query} created:>={start.isoformat()}", "sort": "stars", "order": "desc", "per_page": 100}
        data = json.loads(get_text(f"{GITHUB_SEARCH}?{urllib.parse.urlencode(params)}", headers))
        for item in data.get("items", []):
            found.setdefault(item["full_name"].lower(), {
                "repo": item["full_name"], "url": item["html_url"], "stars": item["stargazers_count"],
                "created": item["created_at"][:10], "description": " ".join((item.get("description") or "").split())})
    return sorted(found.values(), key=lambda r: (-r["stars"], r["repo"].lower()))


def check_repo(repo: str) -> tuple[int, str]:
    status, _, headers = request(f"https://github.com/{repo}", method="HEAD")
    return status, headers.get("Location") or headers.get("location") or ""


# ----------------------------------------------------------------------------------------------- screening

def screen_arxiv(found: dict[str, dict], catalog: Catalog, reviewed: Reviewed, cfg: dict) -> tuple[dict, int]:
    core, adjacent, matches, suppressed = [], [], [], 0
    pattern = re.compile(cfg["core_pattern"], re.I)
    for aid, row in sorted(found.items(), key=lambda kv: kv[1]["published"], reverse=True):
        if aid in catalog.arxiv:
            continue
        if reviewed.candidate("arxiv", aid):
            suppressed += 1
            continue
        same = catalog.title_match(row["title"], cfg["title_match_similarity"])
        if same:
            matches.append({**row, "entry": same})
        elif pattern.search(f"{row['title']} {row['abstract']}"):
            core.append(row)
        else:
            adjacent.append(row)
    return {"core": core, "adjacent": adjacent, "title_matches": matches}, suppressed


def screen_zenodo(rows: list[dict], catalog: Catalog, reviewed: Reviewed) -> tuple[list[dict], int]:
    out, suppressed = [], 0
    for row in rows:
        if row["id"] in catalog.zenodo or row["concept"] in catalog.zenodo:
            continue
        if reviewed.candidate("zenodo", row["id"]) or reviewed.candidate("zenodo", row["concept"]):
            suppressed += 1
            continue
        out.append(row)
    return out, suppressed


def screen_github(rows: list[dict], catalog: Catalog, reviewed: Reviewed, cfg: dict) -> tuple[dict, int]:
    """Split new repositories into those that name the topic and those that only mention it in a README."""
    named, readme_only, suppressed = [], [], 0
    pattern = re.compile(cfg["github_name_pattern"], re.I)
    for row in rows:
        key = row["repo"].lower()
        if key in catalog.repos:
            continue
        if reviewed.candidate("github", key):
            suppressed += 1
            continue
        (named if pattern.search(f"{row['repo']} {row['description']}") else readme_only).append(row)
    return {"named": named, "readme_only": readme_only}, suppressed


def screen_revisions(catalog: Catalog, latest: dict[str, dict], reviewed: Reviewed,
                     cutoff: float) -> tuple[dict, int]:
    """Compare each catalogued arXiv entry with its latest arXiv record."""
    found = {"newer": [], "retitled": [], "publication": [], "code": [], "unpinned": []}
    suppressed = 0

    def add(kind: str, entry: dict, signal: str, **fields) -> None:
        nonlocal suppressed
        if reviewed.signal(entry["id"], signal):
            suppressed += 1
        else:
            found[kind].append({"entry": entry["id"], "group": entry["group"], "signal": signal, **fields})

    for entry in catalog.entries:
        aid = entry_arxiv(entry)
        row = latest.get(aid or "")
        if not row:
            continue
        version = f"{aid}v{row['version']}"
        pinned = pinned_version(entry)
        if pinned is not None and row["version"] > pinned:
            add("newer", entry, version, pinned=f"{aid}v{pinned}", latest=version, updated=row["updated"],
                title=row["title"])
        elif pinned is None and entry["group"] == "direct":
            found["unpinned"].append({"entry": entry["id"], "latest": version, "updated": row["updated"]})
        best = max((similarity(row["title"], t) for t in entry_titles(entry)), default=0.0)
        if best < cutoff:
            add("retitled", entry, f"title:{version}", latest=version, title=row["title"])
        if PREPRINT_VENUE.search(entry_venue(entry)):
            for field in ("doi", "journal_ref"):
                if row.get(field):
                    add("publication", entry, f"{field}:{row[field]}", field=field, value=row[field])
        tracks_code = entry["group"] in ("direct", "reports") or entry.get("cataloged_on")
        if tracks_code and not repos_in(json.dumps(entry)):
            for repo in sorted(repos_in(f"{row['comment']} {row['abstract']}")):
                add("code", entry, f"code:{repo}", repo=repo)
    return found, suppressed


def check_links(catalog: Catalog) -> list[dict]:
    problems = []
    for i, repo in enumerate(sorted(catalog.repos)):
        if i:
            time.sleep(0.5)
        status, location = check_repo(repo)
        if status != 200:
            problems.append({"repo": repo, "status": status, "location": location})
    return problems


# ----------------------------------------------------------------------------------------------- digest

def clean(text: str, limit: int | None = None) -> str:
    """Keep external text inert in an issue body: no @-mentions, no #-references, no table breaks."""
    text = re.sub(r"@(?=[A-Za-z0-9])", "@​", text or "")
    text = re.sub(r"#(?=\d)", "#​", text).replace("|", "/")
    if limit and len(text) > limit:
        text = text[:limit].rsplit(" ", 1)[0] + " ..."
    return text


def render(report: dict) -> str:
    lines = [f"# WSP watch {report['generated']}", "",
             f"Window: {report['window'][0]} to {report['window'][1]}. Generated by `scripts/watch.py`; nothing has "
             "been added to the catalog. To act on an item, edit `data/entries.json`. To dismiss it, record the "
             "decision in `config/watch_reviewed.json` so it stops reappearing.", ""]
    if report["warnings"]:
        lines += ["> [!WARNING]", "> These checks did not complete, so their sections below are incomplete:"]
        lines += [f"> - {clean(w)}" for w in report["warnings"]]
        lines.append("")
    arxiv = report.get("arxiv") or {}
    if arxiv:
        lines += [f"## New on arXiv ({len(arxiv['core'])} mention WSP, {len(arxiv['adjacent'])} adjacent)", ""]
        if arxiv["title_matches"]:
            lines += ["**New arXiv ids whose title matches a catalogued entry** (a manuscript may have reached "
                      "arXiv; check and update the entry):", ""]
            lines += [f"- [{clean(r['title'])}]({r['url']}) ({r['published']}) matches `{r['entry']}`"
                      for r in arxiv["title_matches"]]
            lines.append("")
        for r in arxiv["core"]:
            lines.append(f"- [ ] **[{clean(r['title'])}]({r['url']})** ({r['published']}): {clean(r['abstract'], 400)}")
        if arxiv["adjacent"]:
            lines += ["", "<details><summary>Adjacent query hits (titles only)</summary>", ""]
            lines += [f"- [{clean(r['title'])}]({r['url']}) ({r['published']})" for r in arxiv["adjacent"]]
            lines += ["", "</details>"]
        lines.append("")
    if report.get("zenodo") is not None:
        lines += [f"## New on Zenodo ({len(report['zenodo'])})", ""]
        lines += [f"- [ ] [{clean(r['title'])}]({r['url']}) ({r['type'] or 'record'}, {r['created']})"
                  for r in report["zenodo"]] or ["None."]
        lines.append("")
    if report.get("github") is not None:
        gh, cap = report["github"], report["github_max_listed"]

        def repo_line(r: dict) -> str:
            return (f"- [{clean(r['repo'])}]({r['url']}) ({r['stars']} stars, {r['created']}): "
                    f"{clean(r['description'], 160) or 'no description'}")

        lines += [f"## New GitHub repositories ({len(gh['named'])} name the topic, "
                  f"{len(gh['readme_only'])} mention it only in a README)", ""]
        lines += [repo_line(r) for r in gh["named"][:cap]] or ["None name the topic."]
        if len(gh["named"]) > cap:
            lines.append(f"- ... and {len(gh['named']) - cap} more with fewer stars.")
        if gh["readme_only"]:
            lines += ["", f"<details><summary>README-only matches, most starred first (top {cap})</summary>", ""]
            lines += [repo_line(r) for r in gh["readme_only"][:cap]]
            lines += ["", "</details>"]
        lines.append("")
    rev = report.get("revisions")
    if rev is not None:
        lines += ["## Catalogued papers with changes", ""]
        labels = {"newer": "Newer arXiv version than the one reviewed", "retitled": "arXiv title differs from the catalog",
                  "publication": "DOI or journal reference on arXiv (possible formal publication)",
                  "code": "GitHub link on arXiv for an entry without code"}
        any_change = False
        for kind, label in labels.items():
            if not rev[kind]:
                continue
            any_change = True
            lines += [f"**{label}**", ""]
            for r in rev[kind]:
                detail = {"newer": lambda r: f"{r['pinned']} -> {r['latest']} ({r['updated']})",
                          "retitled": lambda r: f"now \"{clean(r['title'])}\" ({r['latest']})",
                          "publication": lambda r: f"{r['field']}: {clean(r['value'])}",
                          "code": lambda r: f"https://github.com/{r['repo']}"}[kind](r)
                lines.append(f"- [ ] `{r['entry']}`: {detail}")
            lines.append("")
        if not any_change:
            lines += ["None.", ""]
        if rev["unpinned"]:
            lines += [f"<details><summary>{len(rev['unpinned'])} direct entries do not record which arXiv version "
                      "was reviewed</summary>", "",
                      "Set `source_version` after checking the entry against that version; newer versions are then "
                      "reported.", ""]
            lines += [f"- `{r['entry']}`: latest {r['latest']} ({r['updated']})" for r in rev["unpinned"]]
            lines += ["", "</details>", ""]
    links = report.get("links")
    if links is not None:
        lines += [f"## Code links ({links['checked']} repositories checked)", ""]
        lines += [f"- [ ] `{r['repo']}`: HTTP {r['status']}" + (f", redirects to {r['location']}" if r["location"] else "")
                  for r in links["problems"]] or ["All resolve."]
        lines.append("")
    if report["suppressed"]:
        lines += [f"{report['suppressed']} items already decided in `config/watch_reviewed.json` are not shown.", ""]
    body = "\n".join(lines)
    if len(body) > ISSUE_LIMIT:
        body = body[:ISSUE_LIMIT].rsplit("\n", 1)[0] + "\n\n(Truncated; see watch_report.json in the run artifacts.)\n"
    return body


def actionable(report: dict) -> bool:
    arxiv = report.get("arxiv") or {}
    rev = report.get("revisions") or {}
    return bool(report["warnings"] or arxiv.get("core") or arxiv.get("adjacent") or arxiv.get("title_matches")
                or report.get("zenodo") or (report.get("github") or {}).get("named")
                or any(rev.get(k) for k in ("newer", "retitled", "publication", "code"))
                or (report.get("links") or {}).get("problems"))


# ----------------------------------------------------------------------------------------------- main

def run(today: dt.date, days: int, sources: set[str], cfg: dict, catalog: Catalog, reviewed: Reviewed) -> dict:
    start = today - dt.timedelta(days=days)
    report: dict = {"generated": today.isoformat(), "window": [start.isoformat(), today.isoformat()],
                    "warnings": [], "failed": [], "suppressed": 0, "github_max_listed": cfg["github_max_listed"]}

    def attempt(name: str, func):
        try:
            return func()
        except Exception as exc:  # each source is independent; the failure is reported, not hidden
            report["warnings"].append(f"{name}: {type(exc).__name__}: {exc}")
            report["failed"].append(name)
            return None

    if "arxiv" in sources:
        found = attempt("arXiv search", lambda: fetch_arxiv_window(cfg["arxiv_queries"], start, today))
        if found is not None:
            report["arxiv"], n = screen_arxiv(found, catalog, reviewed, cfg)
            report["suppressed"] += n
    if "zenodo" in sources:
        rows = attempt("Zenodo search", lambda: fetch_zenodo(cfg["zenodo_query"], start))
        if rows is not None:
            report["zenodo"], n = screen_zenodo(rows, catalog, reviewed)
            report["suppressed"] += n
    if "github" in sources:
        rows = attempt("GitHub repository search", lambda: fetch_github(cfg["github_queries"], start))
        if rows is not None:
            report["github"], n = screen_github(rows, catalog, reviewed, cfg)
            report["suppressed"] += n
    if "revisions" in sources:
        ids = sorted({a for a in (entry_arxiv(e) for e in catalog.entries) if a})
        latest = attempt("arXiv metadata for catalogued papers", lambda: fetch_arxiv_ids(ids))
        if latest is not None:
            missing = sorted(set(ids) - set(latest))
            if missing:
                report["warnings"].append(f"arXiv returned no record for {len(missing)} catalogued ids: "
                                          + ", ".join(missing[:20]))
            report["revisions"], n = screen_revisions(catalog, latest, reviewed, cfg["title_match_similarity"])
            report["suppressed"] += n
    if "links" in sources:
        problems = attempt("code-link check", lambda: check_links(catalog))
        if problems is not None:
            report["links"] = {"checked": len(catalog.repos), "problems": problems}
    return report


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    parser.add_argument("--days", type=int, help="window length in days (default: config window_days)")
    parser.add_argument("--today", type=dt.date.fromisoformat, default=dt.datetime.now(dt.timezone.utc).date())
    parser.add_argument("--only", default=",".join(SOURCES), help="comma-separated subset of " + ",".join(SOURCES))
    parser.add_argument("--out-dir", type=Path, default=ROOT)
    args = parser.parse_args(argv)
    sources = {s.strip() for s in args.only.split(",") if s.strip()}
    if sources - set(SOURCES):
        parser.error(f"unknown sources: {sorted(sources - set(SOURCES))}")
    cfg = json.loads(CONFIG.read_text(encoding="utf-8"))
    catalog = Catalog(json.loads(ENTRIES.read_text(encoding="utf-8"))["entries"])
    reviewed = Reviewed(json.loads(REVIEWED.read_text(encoding="utf-8")))
    report = run(args.today, args.days or cfg["window_days"], sources, cfg, catalog, reviewed)
    args.out_dir.mkdir(parents=True, exist_ok=True)
    (args.out_dir / "watch_report.json").write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n",
                                                    encoding="utf-8")
    (args.out_dir / "watch_digest.md").write_text(render(report), encoding="utf-8")
    has_items = actionable(report)
    if os.environ.get("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as fh:
            fh.write(f"actionable={'true' if has_items else 'false'}\n")
    print(f"watch: {len(report['warnings'])} warnings, actionable={has_items}, suppressed={report['suppressed']}")
    for warning in report["warnings"]:
        print("warning:", warning, file=sys.stderr)
    return 1 if len(report["failed"]) == len(sources) else 0  # fail the run only when no check completed


if __name__ == "__main__":
    raise SystemExit(main())
