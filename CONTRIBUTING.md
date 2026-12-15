# Contributing / 参与贡献

This is a research-oriented bibliography. We distinguish direct WSP research from related weight-centric methods and from untested future WSP hypotheses.

## One canonical source / 单一数据源

- Edit **data/entries.json** for papers, reports, projects, and resources.
- **data/updates.json** is an optional historical changelog; do not display it in the READMEs. Prefer concise, dated review notes in `docs/` for substantive updates.
- Edit **data/sections.json** for the six Weight-Centric reading tracks.
- Do not manually edit content between generated START and END comments in Markdown files.
- Text outside the generated regions stays editable.

After editing, run:

~~~bash
python3 scripts/validate.py
python3 scripts/build.py
python3 scripts/build.py --check
~~~

Commit changes to the JSON and all regenerated Markdown files.

## Automated watch / 自动追踪

Twice a week, `.github/workflows/watch.yml` opens a `wsp-watch` issue listing new arXiv, Zenodo and GitHub candidates and changes to catalogued papers (newer arXiv versions, retitles, publication hints, broken code links). It never edits the data. Act on an item by editing `data/entries.json`; dismiss it by recording the decision in `config/watch_reviewed.json`. Details: [docs/automation.md](docs/automation.md).

每周两次自动生成 `wsp-watch` issue，列出新候选及已收录论文的变化；它不修改数据。处理方式见 [docs/automation.md](docs/automation.md)。

## Featured reading / 首页精选

Keep the **Start Here / Research question** table to about **five direct-WSP questions, at most three papers per question**, with the English and Chinese versions aligned. Keep each Start Here cell to brief paper names with links; put evidence and methodological details in the full catalog. Select complementary works for substantive experiments, useful controls, held-out evaluation and a distinct research contribution. An additional clearly labeled **weight-centric foundation** row is permissible when it introduces an important adjacent paradigm with substantive evidence and public artifacts; it must not be presented as direct agent-authored WSP. Normally exclude blogs, conjectures and studies awaiting evidence review; exceptionally, a first-party technical write-up accompanying released code and model checkpoints can be featured with explicit publication-status and scope caveats. Adding a paper to the bibliography does not automatically make it featured.

首页表格保持简短链接，不在表格内写长篇实验描述。原则上保持约五项直接 WSP 研究问题，每项最多三篇，按实质实验、有效对照、留出评估与互补性选择，不凑数量。若某项权重相关基础研究引入了重要、独立的方法范式，且提供实质证据和公开产物，可额外设置一行，但必须明确标注并非智能体直接编写权重程序。原则上不将博客、纯猜想或未经实证核查的研究放入精选；第一方技术报告若同时公开代码与模型权重，可作为例外，但须标明未同行评审及适用边界。新增文献先进入完整目录，不自动获得精选资格。

## Data fields / 文献数据格式

Every item has an ID, original title, group, section, canonical HTTPS URL, year, and bilingual display lines. Weight-Centric records additionally have ideas, potential inspirations, and venue text in both languages. A possible WSP inspiration is a testable hypothesis, not an established result.

Groups: direct (direct WSP research), reports (original technical writeups and critiques), related (adjacent methods and foundations), resources (toolkits and data), weight-centric (separate six-track research guide).

## Evidence / 直接 WSP 的证据字段

Each direct research item includes an evidence object containing:

- level: preprint, manuscript, peer-reviewed, technical-report, or blog
- review: source_checked or metadata_only
- gradient_free: true / false / null
- source_url, target_model, intervention, claim, baselines, preservation, transfer, caveat

Keep unknown evidence values null. Do not invent outcomes or infer old-skill preservation from missing evidence. Source-checked means the primary report was inspected, **not** that its results were independently reproduced. Note whether a method repairs an existing behavior, installs a missing capability, transfers fixed numeric deltas, or reruns an executable program.

## Submission policy / 投稿规则

Authors may submit their own work but should disclose authorship, venue status, model/task, evaluation protocol, public code, and evidence scope. Prefer primary papers and first-party projects. Focus on practical research value, not raw number of papers or GitHub stars.

Display a matching GitHub star badge beside each identifiable repository link in both languages, following WeightCode's style: `![GitHub stars](https://img.shields.io/github/stars/OWNER/REPO.svg?logo=github&label=Stars)`. For branch or subdirectory links, the badge uses the parent repository's `OWNER/REPO`. Keep project-only and code-pending labels accurate.

## Research Landscape and searchable catalog

The interactive pages are generated from **the same** `data/entries.json` used by the bilingual README. Add any new paper only once to the canonical dataset; never edit the embedded HTML data by hand.

Edit `data/navigation.json` when adding a new direct-WSP research item or changing the mutually exclusive research-map tracks. Every entry must belong to exactly one leaf (see the build validator). The pages are based on the design pattern used in [Awesome Virtual Cell](https://github.com/Boom5426/Awesome-Virtual-Cell), with a WSP-specific taxonomy.

```bash
python3 scripts/validate.py
python3 scripts/build.py
python3 scripts/build_site.py
python3 scripts/build.py --check
python3 scripts/build_site.py --check
```

The generator writes `index.html` and `landscape.html` at both repository root and under `docs/`, allowing either Pages source option. In GitHub **Settings → Pages**, publish `main` from **/(root)** or **/docs** (depending on repository setup). The public URLs are `https://boom5426.github.io/Awesome-Weight-Space-Programming/` and `.../landscape.html` after Pages deployment.

The README badges assume Pages is enabled. If not, the Markdown lists remain directly available on GitHub. GitHub Actions checks that generated pages are synchronized with JSON and HTML templates.

The research map includes a readable mobile track menu, and the catalog has bilingual UI and search. Use `?lang=zh` for Chinese and deep links such as `?branch=weight-centric&leaf=geometry` for a specific research track. To test the browser-side state (not just the HTML syntax), run:

```bash
node tests/test_site_ui.cjs
```

The catalog displays at most 24 entries initially; its **Show more** button loads the next 24. Evidence-status filters mean *the source was inspected*, never independently reproduced.
