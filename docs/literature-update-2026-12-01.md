# Literature update, 1 December 2026

This round adds 12 entries and moves four catalogued papers to their latest arXiv versions. The additions are six
direct-WSP papers, one weight-centric paper, two related repair baselines and three reports. One of the reports is the
community suggestion in [#18](https://github.com/Boom5426/Awesome-Weight-Space-Programming/issues/18). Full fields
for every entry are in [entries.json](../data/entries.json) and the [evidence matrix](wsp-evidence.md).

All additions are preprints, reports or blogs, not peer-reviewed publications. "Source-checked" means the primary
report was read, not that its results were reproduced.

## Search

- **arXiv API.** Twelve queries, restricted to submissions between 2026-11-25 and 2026-12-01 (up to 100 results each):
  `all:"weight-space programming"`, `all:"weight space programming"`, `all:"weight programming"`,
  `ti:"weight space" AND cat:cs.*`, `abs:"weight-space programming"`, `ti:"weight editing"`,
  `ti:"self-editing" AND cat:cs.*`, `ti:"model editing" AND abs:agent`, `abs:"edit its own weights"`,
  `abs:"edits its own weights"`, `ti:"parameter editing"` and
  `abs:"directly edit" AND abs:weights AND abs:"language model"`. Ten records were not yet in the catalog.
- **Revisions.** Every catalogued direct entry with an arXiv id was compared with its latest arXiv version.
- **Web and GitHub.** A web search for the same terms, and a GitHub repository search for repositories created after
  2026-11-25 that mention weight-space programming.
- **Community.** Open issues and pull requests.

Each candidate was read in full (arXiv HTML or PDF). Code links were checked against the repository README.

## Additions

| Entry | Placement | What is recorded |
| --- | --- | --- |
| [Steering Out of the Loop](https://arxiv.org/abs/2611.38097) | Direct, evaluate | Turning thinking off, with no weight change, recovers 93% of the reproduced *Sparks* MATH-500 gain (7.6% to 51.7%). The edit keeps a 3.1 to 9.3 point single-sample lead over the best decoding fix, but token-matched voting closes it on MATH-500 and GSM8K. |
| [OpenWSP](https://arxiv.org/abs/2611.36676) | Direct, evaluate | 152 read, edit and skill tasks on 360M to 1.7B open models. GPT-6.1 Sol scores 51.0 [45.2, 57.1], Claude Opus 5.5 37.6 and the best open agent 7.5. The strongest agents rely on forward-pass search and score far lower under hand-design rules. Added to Start Here. |
| [Bench the Weights](https://arxiv.org/abs/2611.37936) | Direct, evaluate | 19 agents repair injected bugs in 42 pretrained networks. GPT-6.2 Astra recovers 80.0% of lost performance; most models recover 10% to 38%. The 42 problems are announced for release on 8 December. |
| [WEBench](https://arxiv.org/abs/2611.37841) | Direct, evaluate | Read at v2. GPT-6-Astra passes 1,218 of 1,461 instances (83%), all weight-determined ones, and fails mainly on learned weights graded on real data. Tasks were hardened against Astra itself. Not the same paper as WSP-Scope. |
| [WeightRec](https://arxiv.org/abs/2611.36398) | Direct, install | LLM-written edit programs for sequential recommenders raise NDCG@10 by 60% on average (fine-tuning 29%). Gains concentrate on new and rare items, absolute values are small, and fine-tuning wins on MovieLens-1M with BERT4Rec. No public code. |
| [Edits Without Abilities](https://arxiv.org/abs/2611.39858) | Direct, install | An agent's edits to Qwen3.5-0.8B cut OCR error by up to 46% through output-format changes, add no reading ability and lower MathVision accuracy. A negative result on capability installation. |
| [One Offset, Many Models](https://arxiv.org/abs/2611.39674) | Weight-centric, composition | The averaged constant offset of 31 fine-tune updates raises an untouched base by 8.8 to 10.5 Decision Index points. A strong reference for judging edit gains on decision benchmarks. |
| [Repair-Support Backdoor](https://arxiv.org/abs/2611.38350) | Related, editing foundations | A second behaviour fitted by projected Adam inside the coordinates of a released WSP repair. Gradient-fitted, so not direct WSP. Non-inferiority on instruction following was not established. |
| [VEFR](https://arxiv.org/abs/2611.41264) | Related, editing foundations | Gradient-proposed and evolutionary repair of likelihood-ratio networks for a Higgs-coupling fit. A repair baseline without a language model. |
| [Knowing Is Not Committing](https://doi.org/10.5281/zenodo.24601235) | Reports | Community suggestion (#18), author-disclosed. Rebuilds the *Sparks* math-looping repair and writes a probe-gated closing reflex into 16 MLP neurons. The reflex trails that edit on fresh problems (63 versus 82 of 140), and the gate is a fitted probe. |
| [LoopedWSP](https://mbzuai-oryx.github.io/LoopedWSP/) | Reports | Claude Opus 5.5 writes every weight of looped transformers in code, without training: 100% on 1,000 Maze-Hard mazes with 19,936 weights (26% answering directly) and on the tested Sudoku-Extreme, Tower of Hanoi and GraphWalks sets. The algorithms were known in advance; the same architecture trained from random weights solved no test maze. Found by the GitHub check of the new watch (blog only, not on arXiv). |
| [Auto-WSP Part 1](https://atharva-naik.github.io/blog/awsp-part-1/) | Reports | A LoRA-trained Qwen3.5-4B reads held-out slices of its own MLP neurons (99.8% on a four-way test, 26.3% with shuffled numbers). Weight writing, circuit tracing and activation prediction stay near chance. |

## Revisions

| Entry | Version | Change |
| --- | --- | --- |
| [Robot Foundation Model Repair](https://arxiv.org/abs/2611.31715) | v2, 2026-11-25 | Retitled on arXiv to "Weight-Space Programming for Targeted Repair of Robot Foundation Models". Results unchanged. |
| [FWSP](https://arxiv.org/abs/2611.34612) | v2, 2026-11-27 | Retitled and extended to 23 models and six modalities, with closed-form multi-teacher merging (70.30% four-domain average). The merge is a supervised closed-form fit selected on 1,024 validation items, and the repository named in v2 returns 404. |
| [PAWP-TTS](https://arxiv.org/abs/2611.29455) | v2, 2026-11-28 | Edit results are now labelled exploratory. Zero cross-language side effect is a structural guarantee of the architecture, not a measured result. |
| [WeightCode](https://arxiv.org/abs/2611.25476) | v2, 2026-11-26 | Wording, authors and licence only; numbers unchanged. The record now pins v2. |

## Not added

- [Can LLMs Recover Visual Evidence Lost to Token Compression?](https://arxiv.org/abs/2611.40030) is a protocol and a
  reanalysis of published scores, with no weight-editing experiment. It follows the earlier decisions on `2611.04268`
  and `2611.18690`.
- New GitHub repositories are mostly course projects and replications without a written report. WSPNest, a WSP
  evaluation framework, is at v0.1 with two tasks; it can be reconsidered at its first frozen release.
- Zenodo holds several WSP reports posted in this window. They were found after this review by the new
  [automated watch](automation.md) and are left to its first digest.
